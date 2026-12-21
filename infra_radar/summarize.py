"""Batch LLM summaries + importance scores, with content-addressed caching."""
from __future__ import annotations

import json
from typing import Any, Dict, List, Tuple

from .classify import clean_body, extractive_summary
from .config import Config
from .models import Change
from .scoring import apply_llm_importance
from .utils import log

SYSTEM_PROMPT = """你是一位资深 AI Infra 开源项目观察者。下面是从 GitHub 抓取的新 PR、已合入 PR 或 Release 的元数据。

请逐条生成中文摘要和重要性评分。只能依据给定信息，不得编造 benchmark 数字、性能提升幅度或未提到的能力。

要求：
- summary_zh：1-2 句中文，直接说明改了什么、新增了什么能力。保留关键英文术语和模型名。
- why_zh：1 句中文，说明它对 AI Infra 工程师/系统负载为什么值得关注。
- importance：1-5 的整数。5 = 重要新能力或架构级变化；4 = 重要新特性；3 = 有价值的增强；2 = 小改动；1 = 维护性或低价值。
- 对于 Release，请概括这个版本的主要 feature，不要只复述版本号。
- 只输出 JSON 对象：{"results":[{"id":"...","summary_zh":"...","why_zh":"...","importance":4}]}
"""


def _item_payload(change: Change) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "id": change.id,
        "repo": change.repo_label,
        "kind": change.kind,
        "event": change.event,
        "title": change.title,
        "labels": sorted(change.labels or [])[:10],
        "comments": int(change.comments or 0),
        "reactions": int(change.reactions or 0),
        "body_snippet": clean_body(change.body, 900),
    }
    if change.details_loaded:
        payload["changed_files"] = int(change.changed_files or 0)
        payload["additions"] = int(change.additions or 0)
        payload["deletions"] = int(change.deletions or 0)
    return payload


def _cache_key(cfg: Config, llm: Any, change: Change) -> str:
    model = llm.model_for("summary") if hasattr(llm, "model_for") else "llm"
    return llm.cache.make_key(
        "github-feature-summary",
        model,
        str(cfg.p("llm.prompt_version", "v1") or "v1"),
        _item_payload(change),
    )


def _apply(change: Change, value: Dict[str, Any]) -> bool:
    summary = str(value.get("summary_zh") or "").strip()
    why = str(value.get("why_zh") or "").strip()
    if not summary:
        return False
    change.summary_zh = summary
    change.why_zh = why
    change.summary_source = "llm"
    apply_llm_importance(change, value.get("importance"))
    return True


def summarize_with_llm(
    cfg: Config,
    llm: Any,
    changes: List[Change],
) -> Dict[str, int]:
    """Fill summaries for top candidates. Never raises on LLM failure."""
    stats = {"llm_items": 0, "cache_hits": 0, "failed": 0}
    if not changes:
        return stats
    if llm is None or not getattr(llm, "available", False):
        return stats
    batch_size = max(1, int(cfg.p("scoring.llm_batch_size", 6) or 6))
    pending: List[Tuple[Change, str]] = []
    for change in changes:
        key = _cache_key(cfg, llm, change)
        cached = llm.cache.get(key) if hasattr(llm, "cache") else None
        if isinstance(cached, dict) and _apply(change, cached):
            stats["llm_items"] += 1
            stats["cache_hits"] += 1
            continue
        pending.append((change, key))

    for start in range(0, len(pending), batch_size):
        batch = pending[start : start + batch_size]
        if not batch:
            continue
        payload = [_item_payload(change) for change, _ in batch]
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": "请处理以下条目：\n" + json.dumps(payload, ensure_ascii=False),
            },
        ]
        try:
            data = llm.chat_json(messages, role="summary", max_tokens=None)
        except Exception as exc:  # noqa: BLE001 - degrade to heuristic summaries
            stats["failed"] += len(batch)
            log("LLM 摘要失败：%s（本批降级为抽取式）" % exc)
            continue
        results = data.get("results") if isinstance(data, dict) else data
        if not isinstance(results, list):
            stats["failed"] += len(batch)
            log("LLM 返回格式不符合预期，跳过本批")
            continue
        returned: Dict[str, Dict[str, Any]] = {}
        for result in results:
            if isinstance(result, dict) and result.get("id"):
                returned[str(result["id"])] = result
        for change, key in batch:
            value = returned.get(change.id)
            if not value or not _apply(change, value):
                stats["failed"] += 1
                continue
            if hasattr(llm, "cache"):
                llm.cache.put(key, value)
            stats["llm_items"] += 1
            stats["cache_hits"] += 0
    return stats


def fill_fallback_summaries(changes: List[Change]) -> None:
    for change in changes:
        if not change.summary_zh or change.summary_source != "llm":
            change.summary_zh = change.summary_zh or extractive_summary(change)
            if not change.summary_source:
                change.summary_source = "extractive"
