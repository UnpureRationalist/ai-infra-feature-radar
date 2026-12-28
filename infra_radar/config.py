"""Configuration loading for Infra Feature Radar.

The config is deliberately boring: a YAML file, dotted-path access, and a few
environment overrides for CI and local testing.
"""
from __future__ import annotations

import copy
import os
from pathlib import Path
from typing import Any, Dict, Optional

from .utils import ensure_dir

try:  # PyYAML is listed in requirements.txt.
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None


DEFAULT_REPOS = [
    {"full_name": "vllm-project/vllm", "label": "vLLM", "priority": 1.00},
    {"full_name": "sgl-project/sglang", "label": "SGLang", "priority": 0.98},
    {"full_name": "NVIDIA/Megatron-LM", "label": "Megatron-LM", "priority": 0.95},
    {"full_name": "NVIDIA/TransformerEngine", "label": "TransformerEngine", "priority": 0.90},
    {"full_name": "LMCache/LMCache", "label": "LMCache", "priority": 0.88},
    {"full_name": "kvcache-ai/Mooncake", "label": "Mooncake", "priority": 0.88},
    {"full_name": "ai-dynamo/nixl", "label": "NIXL", "priority": 0.85},
    {"full_name": "pytorch/pytorch", "label": "PyTorch", "priority": 0.95},
    {"full_name": "verl-project/verl", "label": "verl", "priority": 0.88},
    {"full_name": "Niko1221/Strata", "label": "Strata", "priority": 0.90, "track": "Strata"},
]


DEFAULTS: Dict[str, Any] = {
    "product": {
        "name": "Infra Feature Radar",
        "tagline": "每天追踪 AI Infra 开源项目里值得关注的新 feature、已合入 PR、Release、新项目与论文。",
        "repo_url": "https://github.com/UnpureRationalist/ai-infra-feature-radar",
        "site_url": "https://unpurerationalist.github.io/ai-infra-feature-radar/",
    },
    "sources": {
        "github": {
            "api_base": "https://api.github.com",
            "token_env": "GITHUB_TOKEN",
            "window_timezone": "Asia/Shanghai",
            "include_created": True,
            "include_merged": True,
            "include_releases": True,
            "include_prereleases": True,
            "search_per_page": 100,
            "max_search_pages": 10,
            "releases_per_repo": 10,
            "max_release_pages": 2,
            "search_interval_sec": 2.2,
            "unauth_search_interval_sec": 6.3,
            "core_interval_sec": 0.35,
            "request_timeout_sec": 30,
            "max_retry_wait_sec": 180,
            "detail_top_n": 30,
            "cache_enabled": True,
            "repos": DEFAULT_REPOS,
            "orgs": [
                {
                    "org": "deepseek-ai",
                    "label": "DeepSeek",
                    "priority": 0.95,
                    "include_prs": True,
                    "include_releases": True,
                    "include_new_repos": True,
                    "exclude_repo_patterns": [
                        "awesome-*",
                        "profile-data",
                        "open-infra-index",
                    ],
                    "release_repo_lookback_days": 30,
                    "max_repo_pages": 5,
                }
            ],
        },
        "arxiv": {
            "enabled": True,
            "queries": [
                {
                    "id": "deepseek-official",
                    "query": "au:DeepSeek-AI",
                    "track": "DeepSeek",
                    "label": "DeepSeek",
                    "priority": 0.95,
                    "max_results": 50,
                    "title_filter": False,
                    "source_label": "DeepSeek 官方论文",
                },
                {
                    "id": "deepseek-series",
                    "query": "ti:DeepSeek",
                    "track": "DeepSeek",
                    "label": "DeepSeek",
                    "priority": 0.85,
                    "max_results": 200,
                    "title_filter": True,
                    "source_label": "DeepSeek 系列论文",
                },
            ],
            "title_include_patterns": [
                r"^DeepSeek(?:MoE|Math|LLM|-| Elastic Compute)\b",
            ],
            "title_exclude_patterns": [
                r"\bon\s+(?:AMD|NVIDIA|Intel|Ascend|CPU|GPU|ROCm)\b",
                r"\b(?:Case Study|Survey|Evaluation|Evaluating|Benchmark|Security|Robustness|Attack|Prompt Injection|Fine-tuning|Deploying|Adapting|Healthcare|Financial|Bias|Analysis|performance|better|versus|vs\.?|Outperforms?|Thoughtology|GPT-?4|o3-mini|LLaMA)\b",
            ],
            "request_interval_sec": 3.0,
            "request_timeout_sec": 40,
            "cache_enabled": True,
        },
    },
    "filters": {
        "feature_labels": [
            "feature",
            "enhancement",
            "new feature",
            "feature request",
            "feature-request",
        ],
        "performance_labels": [
            "performance",
            "perf",
            "optimization",
            "optimisation",
        ],
        "exclude_labels": [
            "bug",
            "bugfix",
            "documentation",
            "docs",
            "ci",
            "build",
            "dependencies",
            "tests",
            "test",
            "typo",
            "style",
            "chore",
            "refactor",
            "cleanup",
            "revert",
        ],
        "feature_title_patterns": [
            r"^\s*\[(?:feature|enhancement|perf|performance)\]",
            r"\bfeat(?:ure)?\s*(?:\(|:|\b)",
            r"^\s*(?:\[[^\]]+\]\s*)*(?:add|adds|support|supports|introduce|introduces|implement|implements|enable|enables|allow|allows|optimize|optimizes|optimise|improve|improves|new)\b",
            r"\b(?:add|adds|introduce|introduces|implement|implements|support|supports|enable|enables|allow|allows|optimize|optimizes|optimise|improve|improves)\b",
            r"\bnew\s+(?:feature|kernel|backend|mode|path|api|option|capability)\b",
        ],
        "exclude_title_patterns": [
            r"^\s*\[(?:bug|bugfix|docs?|ci|test|tests|refactor|chore|build|revert|release)\]",
            r"\b(?:fix|fixes|fixed|bugfix|typo|bump|revert|deprecat(?:e|ed)|remove|removes|drop|drops)\b",
            r"\b(?:tests?|docs?|documentation|ci|lint|style|refactor|cleanup)\b",
        ],
        "body_feature_patterns": [
            r"\bthis\s+pr\s+(?:adds|introduces|implements|enables|supports)\b",
            r"\badds?\s+(?:support|a\s+new|new)\b",
            r"\bintroduces?\b",
            r"\bnew\s+(?:feature|kernel|backend|mode|api|option)\b",
        ],
        "prerelease_title_patterns": [
            r"\b(?:nightly|rolling|dev|canary)\b",
        ],
        # Nightly builds are published almost every day; keep them available in
        # the config but out of the default daily signal.
        "skip_nightly_releases": True,
        "min_feature_signal": 0.55,
    },
    "topics": {
        "inference_serving": {
            "label": "推理/服务",
            "keywords": [
                "serving", "engine", "scheduler", "scheduling", "continuous batching",
                "speculative", "prefix caching", "paged attention", "pagedattention",
                "prefill", "decode", "latency", "throughput", "ttft", "tpot",
            ],
        },
        "kv_cache_memory": {
            "label": "KV Cache/显存",
            "keywords": [
                "kv cache", "kvcache", "kv-cache", "offload", "offloading", "prefix cache",
                "cache hit", "memory", "vram", "swap", "paged", "page cache",
            ],
        },
        "training_systems": {
            "label": "训练系统",
            "keywords": [
                "training", "train", "megatron", "fsdp", "data parallel", "tensor parallel",
                "pipeline parallel", "sequence parallel", "expert parallel", "optimizer",
                "gradient", "checkpoint", "activation", "mixed precision", "mfu",
            ],
        },
        "kernel_compiler": {
            "label": "Kernel/编译",
            "keywords": [
                "kernel", "triton", "cuda", "cutlass", "cute", "deepgemm", "flash attention",
                "flashattention", "compile", "compiler", "inductor", "fusion", "fused",
                "jit", "cublas", "cublaslt", "rocm", "hip",
            ],
        },
        "communication": {
            "label": "分布式/通信",
            "keywords": [
                "nccl", "nixl", "ncclx", "rdma", "infiniband", "nvlink", "ucx", "allreduce",
                "all-reduce", "alltoall", "all-to-all", "allgather", "all-gather",
                "reduce-scatter", "collective", "communication", "transfer", "remote",
            ],
        },
        "rl_posttraining": {
            "label": "RL/后训练",
            "keywords": [
                "verl", "rlhf", "reinforcement learning", "grpo", "ppo", "dpo", "rollout",
                "reward", "actor", "critic", "post-training", "post training",
            ],
        },
        "quantization": {
            "label": "量化",
            "keywords": [
                "quantization", "quantize", "quantized", "int4", "int8", "fp8", "fp4",
                "awq", "gptq", "nvfp4", "mxfp4", "w4a16", "w8a8",
            ],
        },
        "model_architecture": {
            "label": "模型/架构",
            "keywords": [
                "moe", "mixture of experts", "attention", "mla", "gqa", "sliding window",
                "linear attention", "mamba", "transformer", "multimodal", "vision",
                "diffusion", "embedding", "decoder", "encoder",
            ],
        },
    },
    "scoring": {
        "weights": {
            "feature": 0.25,
            "stage": 0.25,
            "engagement": 0.15,
            "priority": 0.15,
            "scope": 0.20,
        },
        "llm_blend_alpha": 0.35,
        "llm_prefilter_landed": 12,
        "llm_prefilter_proposed": 8,
        "llm_prefilter_track": 3,
        "llm_max_items": 24,
        "llm_batch_size": 6,
        "must_count": 3,
        "scan_count": 5,
        "track_update_count": 3,
        "llm_update_landed": 12,
        "llm_update_progress": 3,
        "llm_update_max": 18,
        "llm_update_batch_size": 4,
        "focus_count": 5,
        "proposed_count": 8,
        "top_table_rows": 100,
    },
    "llm": {
        "enabled": True,
        "provider": "deepseek",
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-chat",
        "api_key_env": "DEEPSEEK_API_KEY",
        "temperature": 0.2,
        "max_tokens": 1800,
        "timeout_sec": 150,
        "max_calls_per_run": 8,
        "prompt_version": "v1",
        "cache_enabled": True,
        "models": {"summary": "", "judge": ""},
    },
    "report": {
        "dir": "reports",
        "data_dir": "data",
        "top_table_rows": 100,
        "archive_page_size": 5,
        "open_after": False,
        "keep_days": 180,
    },
}


def _deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    out = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _deep_merge(out[key], value)
        else:
            out[key] = value
    return out


class Config:
    """Thin wrapper so call sites read like ``cfg.p("scoring.weights.feature", 0.25)``."""

    def __init__(self, data: Dict[str, Any], path: Optional[Path] = None):
        self.data = data
        self.path = Path(path).resolve() if path else None
        self.root = self.path.parent if self.path else Path.cwd()

    @classmethod
    def load(cls, path: Optional[str] = None) -> "Config":
        candidates = []
        if path:
            candidates.append(Path(path))
        if os.environ.get("INFRA_RADAR_CONFIG"):
            candidates.append(Path(os.environ["INFRA_RADAR_CONFIG"]))
        candidates.append(Path.cwd() / "config.yaml")
        candidates.append(Path(__file__).resolve().parent.parent / "config.yaml")

        for candidate in candidates:
            if candidate and candidate.exists():
                raw = cls._read(candidate)
                cfg = cls(_deep_merge(DEFAULTS, raw or {}), candidate)
                cfg._apply_env_overrides()
                cfg._prepare_paths()
                return cfg

        cfg = cls(copy.deepcopy(DEFAULTS), Path.cwd() / "config.yaml")
        cfg._apply_env_overrides()
        cfg._prepare_paths()
        return cfg

    def _apply_env_overrides(self) -> None:
        overrides = {
            "INFRA_RADAR_LLM_BASE_URL": "llm.base_url",
            "INFRA_RADAR_LLM_MODEL": "llm.model",
            "INFRA_RADAR_LLM_API_KEY_ENV": "llm.api_key_env",
            "INFRA_RADAR_DATA_DIR": "report.data_dir",
            "INFRA_RADAR_REPORTS_DIR": "report.dir",
            "INFRA_RADAR_GITHUB_TOKEN_ENV": "sources.github.token_env",
        }
        for env_key, dotted in overrides.items():
            value = os.environ.get(env_key)
            if value:
                self.set(dotted, value)

    @staticmethod
    def _read(path: Path) -> Dict[str, Any]:
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json" or yaml is None:
            import json

            return json.loads(text)
        return yaml.safe_load(text) or {}

    def _prepare_paths(self) -> None:
        for key in ("data_dir", "dir"):
            raw = self.p("report." + key, None)
            if not raw:
                continue
            p = Path(raw)
            if not p.is_absolute():
                p = self.root / p
            self.data["report"][key] = str(p)
        ensure_dir(self.data_dir)
        ensure_dir(self.reports_dir)

    def p(self, dotted: str, default: Any = None) -> Any:
        node: Any = self.data
        for part in dotted.split("."):
            if not isinstance(node, dict) or part not in node:
                return default
            node = node[part]
        return node

    def set(self, dotted: str, value: Any) -> None:
        parts = dotted.split(".")
        node = self.data
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = value

    @property
    def data_dir(self) -> Path:
        p = Path(self.p("report.data_dir", "data"))
        ensure_dir(p)
        return p

    @property
    def reports_dir(self) -> Path:
        p = Path(self.p("report.dir", "reports"))
        ensure_dir(p)
        return p

    @property
    def cache_dir(self) -> Path:
        p = self.data_dir / "cache"
        ensure_dir(p)
        return p

    @property
    def repos(self) -> list:
        return list(self.p("sources.github.repos", []) or [])

    @property
    def topics(self) -> Dict[str, Any]:
        return dict(self.p("topics", {}) or {})

    @property
    def weights(self) -> Dict[str, float]:
        weights = dict(self.p("scoring.weights", {}) or {})
        total = sum(float(v) for v in weights.values()) or 1.0
        return {k: float(v) / total for k, v in weights.items()}

    def dump_effective(self) -> Dict[str, Any]:
        return copy.deepcopy(self.data)


def write_default_config(path: Path) -> Path:
    packaged = Path(__file__).resolve().parent.parent / "config.yaml"
    target = Path(path)
    ensure_dir(target.parent)
    if packaged.exists() and packaged.resolve() != target.resolve():
        target.write_text(packaged.read_text(encoding="utf-8"), encoding="utf-8")
    return target
