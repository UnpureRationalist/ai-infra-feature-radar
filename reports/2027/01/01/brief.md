# 2027-01-01 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-31 00:00 – 2027-01-01 00:00（Asia/Shanghai）
> 关键动态 298 条（已落地 102 / 在途 196）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [Add format-neutral TE custom recipe support (--custom-recipe)](https://github.com/NVIDIA/Megatron-LM/pull/7176)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 新增 --custom-recipe 选项，将 Transformer Engine 的 CustomRecipe 作为一等量化模式支持，不再通过伪造 FP8/FP4 格式来路由。

> 这让自定义量化配方可以原生接入训练流程，便于工程师在不改动格式语义的前提下扩展低精度训练方案。

证据：[Add format-neutral TE custom recipe support (--custom-recipe)](https://github.com/NVIDIA/Megatron-LM/pull/7176)

### 2. [[Feat] [MLU] attention: Support speculative decoding for DSA](https://github.com/sgl-project/sglang/pull/62045)
`SGLang` · 新功能 · 已落地

SGLang 在 MLU 上为 DeepSeek Sparse Attention（DSA）新增投机解码支持，目标模型可在一次前向中验证一串草稿 token，并限制每个查询只能访问其位置可见的 KV 条目。

> 该能力将投机解码扩展到稀疏注意力与 MLU 后端，对 DeepSeek-V3.2、GLM-5.2 等模型的推理吞吐优化有直接价值。

证据：[[Feat] [MLU] attention: Support speculative decoding for DSA](https://github.com/sgl-project/sglang/pull/62045)

### 3. [[Perf] moe: Reserve SMs in Blackwell MegaMoE for concurrent HiCache/HiSparse kernel IO](https://github.com/sgl-project/sglang/pull/57435)
`SGLang` · 性能优化 · 已落地

SGLang 在 Blackwell（SM100+）的 MegaMoE 持久化内核中新增可配置的 SM 预留机制，为 HiCache/HiSparse 等并发内核 IO 留出 SM，避免 MegaMoE 全网格同步因 CTA 无法同时驻留而失败。

> 该改动解决了 Blackwell 上 MoE 持久化内核与并发 IO 内核争抢 SM 导致的同步死锁/阻塞问题，对高吞吐 MoE 推理的并发调度与资源隔离有直接价值。

证据：[[Perf] moe: Reserve SMs in Blackwell MegaMoE for concurrent HiCache/HiSparse kernel IO](https://github.com/sgl-project/sglang/pull/57435)

## 值得扫一眼

- **SGLang** · 新功能 — [Feat] [NPU] moe: Support Ascend DWDP with composite VMM weights
- **SGLang** · 性能优化 — [Perf] model_executor: Add VerifyMetadataRunner to overlap graph-captured target-verify metadata prep
- **SGLang** · 性能优化 — [Perf] [NVIDIA] inkling2: Full-K Marlin tile for SM90 speculative-verify expert GEMMs
- **SGLang** · 性能优化 — [Perf] [NVIDIA] moe: Generalize Blackwell MXFP4 prefill MoE to TP/EP shapes and extend decode MoE to M=512
- **SGLang** · 性能优化 — [Perf] speculative: Enable seedless EAGLE draft CUDA graph for disaggregated decode

## Strata 动态

- Release · Strata 0.2.48 — Strata 0.2.48（引擎与 Control 0.1.100）发布，新增自动 2-GPU 张量并行（TP=2）、面向 NemoChonk-Nano-95B 的连续文本批处理（--parallel 2..4），并带来 Blackwell（RTX 50 系列）上比特精确的 Qwen4 加速及稳定性改进。
- 新功能 · [Engine] Add opt-in lossless hybrid spine+tree speculative decoding to core q4_lite — Strata 引擎为核心 q4_lite 路径新增可选的、无损的 spine+tree 混合投机解码能力。
- 新功能 · [Engine] Add opt-in STRATA_RDNA23=1 support for RX 5700 / RX 5700 XT (gfx1010) — Problem and result
STRATA_RDNA23=1 previously rejected desktop AMD Navi 10 cards (gfx1010: RX 5700 and RX 5700 XT) in rdna23_match_props() and hip_provider::rdna23_eligible(), preventing Navi 10 users from opting into th…

完整关键动态（含在途）：[298](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6683 tokens · 输出 1968 tokens · 缓存命中 0 次。
