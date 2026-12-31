# 2026-12-31 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-30 00:00 – 2026-12-31 00:00（Asia/Shanghai）
> 关键动态 264 条（已落地 65 / 在途 199）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[XPU] Enable DeepSeek-V4.1 Flash modeling with DeepKLOX and SP ShardQ](https://github.com/vllm-project/vllm/pull/75211)
`vLLM` · 模型/功能支持 · 已落地

vLLM 为 DeepSeek-V4.1 Flash 增加 Intel XPU 建模支持（DeepKLOX 内核、SP 融合 ShardQ、Engram 与 DSpark 投机解码），并在 SM90 TP8 上启用 NVLink 多播 mHC 融合与 LamportAllGather 解码优化。

> 这扩展了 DeepSeek-V4.1 在 Intel GPU 与 Hopper 多卡上的可运行性和解码性能，对多硬件后端部署与 TP8 推理优化有直接参考价值。

证据：[[XPU] Enable DeepSeek-V4.1 Flash modeling with DeepKLOX and SP ShardQ](https://github.com/vllm-project/vllm/pull/75211)；[[Perf][DeepSeek-V4.1][SM90] Enable NVLink multicast mHC fusion and LamportAllGather on TP8](https://github.com/vllm-project/vllm/pull/79035)

### 2. [[Store] Add durable weight upsert lifecycle and native RPCs](https://github.com/kvcache-ai/Mooncake/pull/6523)
`Mooncake` · 新功能 · 已落地

Mooncake Store 新增持久化权重 upsert 生命周期与原生 RPC，通过 lineage 跟踪权重代际，支持 PUT_FIRST/DELETE_FIRST 等替换策略。

> 权重热更新与代际管理是分布式推理/训练存储的关键能力，该改动让 Store 能安全地在线替换模型权重。

证据：[[Store] Add durable weight upsert lifecycle and native RPCs](https://github.com/kvcache-ai/Mooncake/pull/6523)

### 3. [Add tensor-parallel Muon Hyperball optimizers](https://github.com/NVIDIA/Megatron-LM/pull/6422)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 新增张量并行 Muon Hyperball 优化器（muon_h）及切线约束变体 muon_ht，支持跨 dense/expert TP 计算逻辑 Frobenius 范数与内积。

> 为大规模训练提供可扩展的 Muon 系列优化器实现，影响训练侧优化器并行策略与收敛行为。

证据：[Add tensor-parallel Muon Hyperball optimizers](https://github.com/NVIDIA/Megatron-LM/pull/6422)

## 值得扫一眼

- **SGLang** · 新功能 — [Feat] kernels: Add GLM LoopLM dual-bank sparse MLA, DSA indexer, MXFP8 GEMM, and MoE kernels
- **Megatron-LM** · 新功能 — [Dev] Support document-local zigzag context parallelism for packed DSv4 attention
- **SGLang** · 性能优化 — [Perf] diffusion: Add bit-exact fused Snake/SnakeBeta Triton kernel
- **SGLang** · 新功能 — [Feat] diffusion: [sglang-miles] Support encoder_only VAE load mode and partial H3 VAE loading
- **vLLM** · 性能优化 — [Perf][KV Offload] Add layer-major CPU layout and contiguous-run copy coalescing

## DeepSeek 动态

- [DeepInfer] 新功能 · feat(v41f): query per-op supported AI core counts and guard m < 65536 — Allow Ascend V41F fused projections (v41f_wv_o_proj and v41f_qkv_lora) to independently query supported AI core counts from deep_gemm.experimental, and guard can_use_v41f_qkv_lora against m >= 65536.

1.…
- [DeepInfer] 新功能 · feat(sm120): add the W4A8 MegaMoE EP backend — [SM120] Add W4A8 MegaMoE EP as the default backend for supported EP4 and EP8 configurations
Overview

This PR adds megamoe_ep for expert parallelism across 4 or 8 SM120 GPUs.…
- [DeepGEMM-Ascend] 新功能 · feat(experimental): support 28-AICore v41f_qkv_lora kernel — Add 28-AICore Ascend 950 support for deep_gemm.experimental.v41f_qkv_lora while preserving full 32-AICore compatibility and optimizing 28-core tiling and GM-to-UB pipeline utilization.

v41f_qkv_lora previously asserted…

## Strata 动态

- Release · Strata 0.2.47 — Strata 0.2.47 发布，新增覆盖 8GB 显卡到 96GB 工作站及统一内存的 Universal ALL-GPU Dynamic Vision，并重构 Windows 杀毒/Defender 架构以消除后台 PowerShell 进程，同时对 Qwen4-35B-A3B 等模型进行速度与长上下文升级。
- Release · Strata 0.2.46 — Strata 0.2.46 是快速稳定化版本，修复了 v0.2.45 之后在 Linux AMD GPU、Apple Silicon Mac、Windows AMD GPU、Qwen4 混合精度包、Muse-Glimmer drafting 以及桌面应用设置与焦点方面的启动和稳定性回归。
- 新功能 · [Engine] inkling2: enable FP8 ctrl + FP16 router fast cache on GGUF (sm_89+) — Problem and result
On fmt=gguf Inkling-2-Mini models, Rtx5090Fp8Engine::init() returns early because attention weights are not all FMT_BF16/FMT_Q8ROW (for example, Huihui-Inkling-2-Mini-abliterated-GSQ-RCO-IQ3_S.gguf con…

完整关键动态（含在途）：[264](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6576 tokens · 输出 2055 tokens · 缓存命中 0 次。
