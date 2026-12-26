# 2026-12-26 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-25 00:00 – 2026-12-26 00:00（Asia/Shanghai）
> 关键动态 175 条（已落地 45 / 在途 130）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Feat] mistral_large_5: Support Mistral 5 (Nano & Flash) on Nemotron Shortcut with Sparse MQA, MX experts & fused kernels](https://github.com/sgl-project/sglang/pull/60501)
`SGLang` · 新功能 · 已落地

SGLang 合入 Mistral 5（Nano 与 Flash）支持，基于 Nemotron Shortcut 架构，结合稀疏 MQA、MX 专家与融合内核，并依赖已合入的 Blackwell MXFP4 MoE 等前置能力。

> 为 SGLang 新增 Mistral 5 模型服务路径及 Blackwell 热路径融合，直接影响新模型部署与推理性能。

证据：[[Feat] mistral_large_5: Support Mistral 5 (Nano & Flash) on Nemotron Shortcut with Sparse MQA, MX experts & fused kernels](https://github.com/sgl-project/sglang/pull/60501)

### 3. [[Perf] [AMD] moe: Gluon FP8 MoE kernel for gpt-oss on gfx1250](https://github.com/sgl-project/sglang/pull/60764)
`SGLang` · 性能优化 · 已落地

SGLang 为 AMD gfx1250 上的 gpt-oss 新增 Gluon FP8 MoE kernel，使 gpt-oss-120b 在 TP2/EP2 与 fp8 量化下不再依赖 Triton runner 执行 MoE。

> 该改动为 AMD 新架构上的 FP8 MoE 推理提供了专用 kernel，有助于提升 gpt-oss 在 SGLang 中的 AMD 部署效率。

证据：[[Perf] [AMD] moe: Gluon FP8 MoE kernel for gpt-oss on gfx1250](https://github.com/sgl-project/sglang/pull/60764)

### 4. [[Perf] [AMD] quantization/fp8: Fuse the fp8 quant into the block-scale GEMM for GLM-5.3 and MiniMax-M3.1-Flash decode on gfx942](https://github.com/sgl-project/sglang/pull/59786)
`SGLang` · 性能优化 · 已落地

SGLang 在 gfx942 上将 FP8 量化融合进 block-scale GEMM，用于 GLM-5.3 和 MiniMax-M3.1-Flash 的 decode，减少每步的 kernel launch 开销。

> decode 阶段大量短 kernel 的启动开销是 AMD 上的关键瓶颈，融合量化与 GEMM 可直接降低 launch 次数并改善低延迟推理。

证据：[[Perf] [AMD] quantization/fp8: Fuse the fp8 quant into the block-scale GEMM for GLM-5.3 and MiniMax-M3.1-Flash decode on gfx942](https://github.com/sgl-project/sglang/pull/59786)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] [AMD] DCP: push-combine reduce and Gluon q-replicate GEMMs on the ROCm MLA decode path
- **SGLang** · 模型/功能支持 — [Feat] [NPU] deepseek-v4.1: Support interleaved prefill context parallelism
- **SGLang** · 新功能 — [Feat] mistral_large_5: Enable HiCache L2/L3, Direct Linker, and PD disaggregation for Sparse MQA
- **vLLM** · 性能优化 — [Perf][KVConnector] Enable forward-anchored sends for hybrid Mamba models
- **SGLang** · 新功能 — [Feat] diffusion: [sglang-miles] Roll out FLUX.3 Image Klein on the shared rollout controller

## DeepSeek 动态

- [DeepSeek-V3.2-Exp] 新功能 · feat(inference): support cache-aware chunked prefill in DeepSeek Sparse Attention — DeepSeek Sparse Attention 参考实现新增缓存感知的分块 prefill 支持，可在已有 KV cache 且起始位置非零时处理多 token prompt 分块，同时保持因果注意力约束。
- [EPLB] 基础设施 · perf: accelerate CPU balanced packing using a min-heap — DeepSeek 提交了一个性能优化 PR，用最小堆替代对可用 pack 的重复线性扫描，并减少逐项 PyTorch 张量操作，以加速 CPU float32 负载下的 balanced_packing()，同时保持原有贪心放置策略、容量约束和 pack 索引平局规则不变。

完整关键动态（含在途）：[175](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6101 tokens · 输出 1965 tokens · 缓存命中 0 次。
