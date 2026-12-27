# 2026-12-27 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-26 00:00 – 2026-12-27 00:00（Asia/Shanghai）
> 关键动态 164 条（已落地 23 / 在途 141）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Perf] mistral_large_5: Enable text prefill BCG and Sparse MQA draft-extend CUDA graphs](https://github.com/sgl-project/sglang/pull/60502)
`SGLang` · 性能优化 · 已落地

SGLang 为 mistral_large_5 启用文本 prefill 的 BCG 以及 Sparse MQA draft-extend CUDA graphs，在已合入的 Mistral 5 核心模型与 Blackwell 内核基础上补齐图捕获路径。

> 该改动把 Mistral 5 的 prefill 与 draft-extend 纳入 CUDA graph，可降低多模态大模型推理的调度与启动开销，值得关注其图捕获兼容性。

证据：[[Perf] mistral_large_5: Enable text prefill BCG and Sparse MQA draft-extend CUDA graphs](https://github.com/sgl-project/sglang/pull/60502)

### 2. [[Perf] [AMD] dsa: Fuse the MLA KV store into the gfx950 FP4 indexer front](https://github.com/sgl-project/sglang/pull/57953)
`SGLang` · 性能优化 · 已落地

SGLang 在 AMD gfx950 上把 MLA KV 存储融合进 FP4 DSA indexer 前端，将原本五个内核合并为一次前端启动，并同时完成 index-K 存储与 query/gate 打包。

> 针对 decode/verify 批次的 launch-bound 瓶颈做内核融合，对 AMD 平台上的稀疏注意力推理延迟优化有直接参考价值。

证据：[[Perf] [AMD] dsa: Fuse the MLA KV store into the gfx950 FP4 indexer front](https://github.com/sgl-project/sglang/pull/57953)

### 3. [[Feat] quantization: Add compressed-tensors W4A8 FP8 and mixed-precision MoE schemes](https://github.com/sgl-project/sglang/pull/61214)
`SGLang` · 新功能 · 已落地

SGLang 新增 compressed-tensors 的 W4A8 FP8 量化与混合精度 MoE 量化方案支持，可处理嵌套投影采用不同格式的混合精度 checkpoint。

> 扩展了低精度量化与 MoE 混合精度推理的模型覆盖范围，对部署压缩权重模型和降低显存/带宽开销的工程师有直接价值。

证据：[[Feat] quantization: Add compressed-tensors W4A8 FP8 and mixed-precision MoE schemes](https://github.com/sgl-project/sglang/pull/61214)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] fla: Skip unused gated-norm statistics in the Triton kernel
- **SGLang** · 性能优化 — [Perf] quantization: Repack NVFP4/MXFP4 Marlin MoE experts in place (peak load memory 1.56 -> 0.39 GiB per layer)
- **SGLang** · 性能优化 — [Perf] diffusion: Accelerate Vidu-S3 VAE encode/decode with Wan VAE fast paths and batched graphed tiles
- **SGLang** · 性能优化 — [Perf] bailing: Run trtllm_mla MLA layers as eager breaks in breakable prefill graphs
- **SGLang** · 性能优化 — [Perf] beam_search: Pack device-history beam output as flat bytes over IPC

## DeepSeek 动态

- [deepseek-harness] Release · v0.4.0-alpha.2 — DeepSeek 发布 v0.4.0-alpha.2，新增会话全文搜索（覆盖标题、正文、思考与工具调用内容并接入模型搜索工具），并优化长会话流畅度、插件推荐卡与多项问题修复。

完整关键动态（含在途）：[164](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：4 次调用 · 输入 5732 tokens · 输出 1715 tokens · 缓存命中 0 次。
