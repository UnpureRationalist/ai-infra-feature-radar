# 2026-12-29 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-28 00:00 – 2026-12-29 00:00（Asia/Shanghai）
> 关键动态 197 条（已落地 41 / 在途 156）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[XPU] Enable DeepSeek-V4 modeling with DeepKLOX and SP ShardQ](https://github.com/vllm-project/vllm/pull/75210)
`vLLM` · 新功能 · 已落地

vLLM 在 Intel Xe3P XPU 上启用 DeepSeek-V4 建模，接入 intel/DeepKLOX 内核与序列并行 ShardQ（sparse_mla_shard_q_mode="fuse_sp"），并新增零拷贝 TP 分片权重支持。

> 为 Intel GPU 平台上的 DeepSeek-V4 推理补齐了稀疏 MLA 与张量并行权重分片能力，值得关注多硬件后端的模型支持进展。

证据：[[XPU] Enable DeepSeek-V4 modeling with DeepKLOX and SP ShardQ](https://github.com/vllm-project/vllm/pull/75210)

### 6. [[veomni, vllm, hardware] feat: support DeepSeek-V4.1 VeOmni to vLLM-Ascend weight sync and R3 alignment](https://github.com/verl-project/verl/pull/9513)
`verl` · 新功能 · 已落地

What does this PR do?

Enables end-to-end training-to-inference weight synchronization, R3 router-replay log-prob alignment, and synchronous multimodal RL training between VeOmni and vLLM-Ascend for DeepSeek-V4.1-Flash o…

证据：[[veomni, vllm, hardware] feat: support DeepSeek-V4.1 VeOmni to vLLM-Ascend weight sync and R3 alignment](https://github.com/verl-project/verl/pull/9513)

### 10. [[Feat] spec: support DSpark MLA, KDA verify trimming, and draft SWA window](https://github.com/sgl-project/sglang/pull/61873)
`SGLang` · 新功能 · 已落地

SGLang 为 DSpark 投机解码新增 MLA draft 支持、KDA verify 裁剪以及 draft 滑动注意力窗口，并接入 target backend 的 verify 状态提交钩子。

> 扩展了投机解码对 MLA 与滑动窗口注意力的支持，影响 draft 模型结构与验证流程，对使用 DSpark 的推理系统工程师有参考价值。

证据：[[Feat] spec: support DSpark MLA, KDA verify trimming, and draft SWA window](https://github.com/sgl-project/sglang/pull/61873)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] spec: raise the post-verify graph key bound over a high-water pool reservation
- **SGLang** · 性能优化 — [Perf] [NVIDIA] inkling2: Persist CuTeDSL kernels in SGLANG_CUTE_AOT_CACHE_DIR
- **SGLang** · 性能优化 — [Perf] hisparse: Copy speculative misses in host-address order
- **SGLang** · 性能优化 — [Perf] unlimited_ocr_v2: Pack attention projections, trim DASH metadata and graph the vision encoder
- **vLLM** · 性能优化 — [ROCm][Perf][Kimi-K3] Tune the AttnRes Triton kernel on gfx950

## DeepSeek 动态

- [3FS] 新功能 · feat(kvcache): add opt-in contiguous prefix CHECK with GC invalidation — DeepSeek 的 kvcache 新增可选的连续前缀 CHECK 服务，并在 kvcache-bench 中集成，用于在 GC 移除共享祖先时仍能获取可复用连续 KV 前缀长度，同时保持原有逐键 CHECK/READ 行为不变。

## Strata 动态

- 新功能 · [Engine] nemochonk: add native batched decode slots — Strata 的 NemoChonk 引擎在 NCX 服务路径中新增原生批量解码槽位，支持每槽独立的上下文/KV/MTP 状态和批量 decode/MTP 处理，并通过 --batch 接入启动与显存规划，最多 8 个槽位。
- 新功能 · [Benchmark] add RX 7700 XT 12 GB (gfx1101) community deployment report: Qwen4-35B-A3B Compact 60–74 tok/s, Qwen3.8 IQ3_XXS 23.8 tok/s — Problem and result

There is no entry in docs/bench-results for a 12 GB RDNA3 card (RX 7700 XT, gfx1101) running Qwen4-35B-A3B or Qwen3.8-Flash-Next.…
- 新功能 · [Engine] ncx(hip-iq): add L0-cached M=2..4 K<=1536/Q8_0 GEMV, native RDNA2 rd32_a2, and MT=3 specialization — Problem and result
On HIP decode/verify (T = 2..4), three inefficiencies remain in engine/src/nemochonk/ncx/ncx_hip_iq.cuh:
1. rd32_a2 splits every 32-bit load into two 16-bit __ldg loads + shift + OR on RDNA2 (gfx103x),…

完整关键动态（含在途）：[197](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6074 tokens · 输出 1963 tokens · 缓存命中 0 次。
