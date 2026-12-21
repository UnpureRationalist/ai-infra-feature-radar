"""Feature / enhancement detection and text enrichment for GitHub items."""
from __future__ import annotations

import html as _html
import re
from typing import Any, Dict, List, Tuple

from .config import Config
from .models import Change
from .utils import clean_text, truncate


def _patterns(cfg: Config, key: str) -> List[str]:
    value = cfg.p("filters." + key, []) or []
    if isinstance(value, str):
        value = [value]
    return [str(item) for item in value]


def _matches(patterns: List[str], text: str) -> bool:
    text = text or ""
    for pattern in patterns:
        try:
            if re.search(pattern, text, flags=re.I):
                return True
        except re.error:
            # A malformed user regex should not crash the whole digest.
            if pattern.lower() in text.lower():
                return True
    return False


def normalize_labels(labels: List[str]) -> List[str]:
    return [str(label).strip().lower() for label in (labels or []) if str(label).strip()]


def _label_matches(labels: List[str], wanted: List[str]) -> bool:
    """Match both exact labels (``feature``) and composite labels (``ci/build``).

    GitHub labels are often namespaced: ``ci/build``, ``bug``, ``module: ...``.
    Splitting on non-alphanumerics lets a configured ``ci`` exclude
    ``ci/build`` without matching unrelated strings such as ``debug``.
    """
    wanted = [str(item).strip().lower() for item in wanted if str(item).strip()]
    if not wanted:
        return False
    label_set = set(labels)
    if label_set & set(wanted):
        return True
    for label in labels:
        # Labels like ``ci/build`` and ``type: feature`` are namespaced. Split
        # only on path/namespace separators, not hyphens: ``run-ci`` is a CI
        # trigger label and must not exclude a legitimate feature PR.
        parts = [part.strip() for part in re.split(r"[/:\s]+", label) if part.strip()]
        for item in wanted:
            if item in parts:
                return True
            if " " in item and item in label:
                return True
    return False


def clean_body(body: str, limit: int = 1200) -> str:
    """Remove PR-template noise before showing / sending body excerpts."""
    text = str(body or "")
    text = _html.unescape(text)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<details\b[^>]*>.*?</details>", " ", text, flags=re.S | re.I)
    text = re.sub(r"^\s*[-*]\s*\[[ xX]\]\s*.*$", "", text, flags=re.M)
    text = re.sub(
        r"(?is)^\s*(?:pull request checklist|before submitting).*$",
        " ",
        text,
    )
    text = re.sub(
        r"(?im)^\s*#{1,6}\s*(?:motivation|summary|modifications?|result|description|"
        r"problem|background|what|why|how|testing|benchmark|checklist)\s*$",
        " ",
        text,
    )
    # Strip the most common Markdown syntax so excerpts are readable in plain HTML.
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"(?m)^\s{0,3}#{1,6}\s*", "", text)
    text = re.sub(r"(?m)^\s*[-*+]\s+", "", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"__(.+?)__", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = clean_text(text)
    return truncate(text, max(80, int(limit)), suffix="…")


def detect_feature(change: Change, cfg: Config) -> Tuple[float, List[str]]:
    """Return (signal 0..1, human-readable reasons) for a PR/release."""
    if change.kind == "release":
        if change.prerelease:
            return 0.72, ["新版本发布（预发布）"]
        return 0.86, ["新版本发布"]

    labels = normalize_labels(change.labels)
    feature_labels = _patterns(cfg, "feature_labels")
    performance_labels = _patterns(cfg, "performance_labels")
    exclude_labels = _patterns(cfg, "exclude_labels")
    title = change.title or ""
    body = clean_body(change.body, 2000)

    has_feature_label = _label_matches(labels, feature_labels)
    has_performance_label = _label_matches(labels, performance_labels)
    has_exclude_label = _label_matches(labels, exclude_labels)
    title_feature = _matches(_patterns(cfg, "feature_title_patterns"), title)
    title_excluded = _matches(_patterns(cfg, "exclude_title_patterns"), title)
    body_feature = _matches(_patterns(cfg, "body_feature_patterns"), body)

    if has_feature_label:
        return 1.0, ["显式 feature / enhancement 标签"]
    if has_exclude_label:
        return 0.0, ["标签含 bug/docs/CI 等排除信号"]
    if title_excluded:
        return 0.0, ["标题含 bugfix/docs/test/refactor 排除信号"]
    if has_performance_label:
        return 0.90, ["performance / perf 标签"]
    if title_feature:
        return 0.90, ["标题命中新增功能 / 增强模式"]
    if body_feature:
        return 0.60, ["正文描述新增能力"]
    return 0.0, []


def detect_topics(change: Change, cfg: Config) -> List[str]:
    """Map a change to a few configured AI Infra topic labels."""
    haystack = " \n".join(
        [
            change.title or "",
            " ".join(change.labels or []),
            clean_body(change.body, 1800),
        ]
    ).lower()
    scored: List[Tuple[int, str]] = []
    for _, topic in (cfg.topics or {}).items():
        label = str((topic or {}).get("label") or "")
        keywords = [str(k).lower() for k in ((topic or {}).get("keywords") or []) if str(k).strip()]
        hits = 0
        for keyword in keywords:
            if keyword in haystack:
                hits += 1
        if hits:
            scored.append((hits, label))
    scored.sort(key=lambda pair: (-pair[0], pair[1]))
    return [label for _, label in scored[:4] if label]


def extractive_summary(change: Change) -> str:
    """A cheap fallback when no LLM key is configured.

    The UI labels this as an automatic excerpt; returning the cleaned text
    directly avoids stacking a second "PR 描述摘录" prefix in front of it.
    """
    excerpt = clean_body(change.body, 220)
    if excerpt:
        return excerpt
    if change.kind == "release":
        return "新版本发布"
    return "已合入" if change.event == "merged" else "新 PR"


def initial_summary(change: Change) -> str:
    if change.summary_zh:
        return change.summary_zh
    return extractive_summary(change)
