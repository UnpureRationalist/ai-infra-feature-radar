"""LLM summaries at the key-update (story) level."""
from __future__ import annotations

import json
from typing import Any, Dict, List, Tuple

from .classify import clean_body
from .config import Config
from .key_updates import KeyUpdate, apply_llm_importance
from .utils import log

SYSTEM_PROMPT = """你是一位资深 AI Infra 开源项目观察者。下面每个条目是一条“关键动态”，可能由 Release、多个相关 PR、论文或新开源项目聚合而成。

请只依据给定证据，为每条动态生成中文摘要、意义和重要性评分。不得编造未提及的数字、性能提升或结论。

要求：
- summary_zh：1-2 句中文，说明这条动态整体发布了什么、新增了什么能力或改进了什么。
- why_zh：1 句中文，说明它对 AI Infra 工程师/系统负载为什么值得关注。
- importance：1-5 的整数。5 = 里程碑级新能力 / 重要新开源项目或论文；4 = 重要新功能、模型支持或版本；3 = 有价值的增强；2 = 小改动；1 = 维护性或低价值。
- 同一动态里的多个 PR 是同一个主题的证据，不要写成互不相关的流水账。
- 只输出 JSON 对象：{"results":[{"id":"...","summary_zh":"...","why_zh":"...","importance":4}]}
"""


def _member_payload(member: Any) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "kind": member.kind,
        "event": member.event,
        "title": member.title,
        "labels": sorted(member.labels or [])[:6],
        "body_snippet": clean_body(member.body, 450),
    }
    if member.comments or member.reactions:
        payload["comments"] = int(member.comments or 0)
        payload["reactions"] = int(member.reactions or 0)
    if member.details_loaded:
        payload["changed_files"] = int(member.changed_files or 0)
        payload["additions"] = int(member.additions or 0)
        payload["deletions"] = int(member.deletions or 0)
    return payload


def _update_payload(update: KeyUpdate) -> Dict[str, Any]:
    members = update.members[:5]
    return {
        "id": update.id,
        "title": update.title,
        "kind": update.kind,
        "status": update.status,
        "repo": update.repo_label,
        "track": update.track,
        "member_count": update.member_count,
        "members": [_member_payload(member) for member in members],
    }


def _cache_key(cfg: Config, llm: Any, update: KeyUpdate) -> str:
    model = llm.model_for("summary") if hasattr(llm, "model_for") else "llm"
    return llm.cache.make_key(
        "key-update-summary",
        model,
        str(cfg.p("llm.prompt_version", "v1") or "v1"),
        _update_payload(update),
    )


def _apply(update: KeyUpdate, value: Dict[str, Any]) -> bool:
    summary = str(value.get("summary_zh") or "").strip()
    why = str(value.get("why_zh") or "").strip()
    if not summary:
        return False
    update.summary_zh = summary
    update.why_zh = why
    update.summary_source = "llm"
    apply_llm_importance(update, value.get("importance"))
    return True


def summarize_updates_with_llm(cfg: Config, llm: Any, updates: List[KeyUpdate]) -> Dict[str, int]:
    stats = {"llm_items": 0, "cache_hits": 0, "failed": 0}
    if not updates or llm is None or not getattr(llm, "available", False):
        return stats
    batch_size = max(1, int(cfg.p("scoring.llm_update_batch_size", 4) or 4))
    pending: List[Tuple[KeyUpdate, str]] = []
    for update in updates:
        key = _cache_key(cfg, llm, update)
        cached = llm.cache.get(key) if hasattr(llm, "cache") else None
        if isinstance(cached, dict) and _apply(update, cached):
            stats["llm_items"] += 1
            stats["cache_hits"] += 1
            continue
        pending.append((update, key))

    for start in range(0, len(pending), batch_size):
        batch = pending[start : start + batch_size]
        if not batch:
            continue
        payload = [_update_payload(update) for update, _ in batch]
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": "请处理以下关键动态：\n" + json.dumps(payload, ensure_ascii=False),
            },
        ]
        try:
            data = llm.chat_json(messages, role="summary", max_tokens=None)
        except Exception as exc:  # noqa: BLE001 - degrade to extractive
            stats["failed"] += len(batch)
            log("关键动态 LLM 摘要失败：%s（本批降级为描述摘录）" % exc)
            continue
        results = data.get("results") if isinstance(data, dict) else data
        if not isinstance(results, list):
            stats["failed"] += len(batch)
            log("关键动态 LLM 返回格式不符合预期，跳过本批")
            continue
        returned: Dict[str, Dict[str, Any]] = {}
        for result in results:
            if isinstance(result, dict) and result.get("id"):
                returned[str(result["id"])] = result
        for update, key in batch:
            value = returned.get(update.id)
            if not value or not _apply(update, value):
                stats["failed"] += 1
                continue
            if hasattr(llm, "cache"):
                llm.cache.put(key, value)
            stats["llm_items"] += 1
    return stats
