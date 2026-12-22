"""Typed containers for tracked PRs and releases."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional

EVENT_LABELS_ZH = {
    "merged": "已合入",
    "opened": "新 PR",
    "released": "Release",
    "new_repo": "新开源项目",
    "paper": "新论文",
}
EVENT_SHORT_ZH = {
    "merged": "合并",
    "opened": "新 PR",
    "released": "发布",
    "new_repo": "新项目",
    "paper": "论文",
}
DIM_LABELS_ZH = {
    "feature": "Feature 信号",
    "stage": "阶段",
    "engagement": "社区热度",
    "priority": "项目优先级",
    "scope": "改动范围",
}
DIMS = ("feature", "stage", "engagement", "priority", "scope")


@dataclass
class Change:
    id: str
    repo: str
    repo_label: str
    kind: str
    title: str
    url: str
    number: Optional[int] = None
    author: str = ""
    body: str = ""
    labels: List[str] = field(default_factory=list)
    state: str = ""
    draft: bool = False
    created_at: str = ""
    updated_at: str = ""
    merged_at: str = ""
    published_at: str = ""
    comments: int = 0
    reactions: int = 0
    author_association: str = ""
    tag_name: str = ""
    prerelease: bool = False
    event: str = ""
    # Organization-level tracking: ``track`` groups all repos of a project
    # (e.g. DeepSeek), while ``context`` keeps the sub-source (repo name/论文).
    track: str = ""
    context: str = ""
    created_in_window: bool = False
    merged_in_window: bool = False
    additions: int = 0
    deletions: int = 0
    changed_files: int = 0
    details_loaded: bool = False
    priority: float = 0.0
    feature_signal: float = 0.0
    feature_reasons: List[str] = field(default_factory=list)
    topics: List[str] = field(default_factory=list)
    summary_zh: str = ""
    why_zh: str = ""
    summary_source: str = ""
    importance: Optional[float] = None
    heuristic: float = 0.0
    llm_score: Optional[float] = None
    final: float = 0.0
    rank: int = 0
    dims: Dict[str, float] = field(default_factory=dict)
    reasons: List[str] = field(default_factory=list)

    @property
    def event_label(self) -> str:
        return EVENT_LABELS_ZH.get(self.event, self.event)

    @property
    def short_event_label(self) -> str:
        return EVENT_SHORT_ZH.get(self.event, self.event)

    @property
    def is_landed(self) -> bool:
        return self.event in ("merged", "released", "new_repo", "paper")

    @property
    def is_proposed(self) -> bool:
        return self.event == "opened"

    @property
    def repo_short(self) -> str:
        return self.repo.split("/")[-1]

    @property
    def change_stats(self) -> str:
        if not self.details_loaded:
            return ""
        parts = []
        if self.changed_files:
            parts.append("%d files" % self.changed_files)
        if self.additions or self.deletions:
            parts.append("+%d/-%d" % (self.additions, self.deletions))
        return " · ".join(parts)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Change":
        allowed = {f for f in cls.__dataclass_fields__}  # type: ignore[attr-defined]
        return cls(**{k: v for k, v in (data or {}).items() if k in allowed})
