# 2026-12-22 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-21 00:00 – 2026-12-22 00:00（Asia/Shanghai）
> 关键动态 188 条（已落地 56 / 在途 132）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155)
`SGLang` · 性能优化 · 已落地

SGLang 为 CPU 后端新增 MXFP4 W4A8 INT8 快速路径，并优化 Intel Xeon AMX/AVX-512 上的 MoE 与量化 GEMM 内核，覆盖小 M 解码和大 M 预填充场景。

> 该改动针对 CPU 推理中 MXFP4 权重解包和临时缓冲区分配开销，有助于提升 Xeon 平台上的量化推理吞吐。

证据：[[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155)

### 2. [[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578)
`SGLang` · 新功能 · 已落地

SGLang 为 Intel CPU 推理启用 GLM4 系列模型支持，包括 GLM-4.5 MoE 以及 GLM4V/GLM4V-MoE，补齐了 CPU 量化、路由和视觉张量并行路径。

> 这扩展了 CPU 推理对 GLM4 多模态和 MoE 模型的支持，对在 Xeon 上部署相关模型具有直接价值。

证据：[[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578)

### 3. [[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819)
`vLLM` · 新功能 · 已落地

vLLM 的 KV Offload 新增基于 NIXL 的多对端拷贝引擎，支持预构建描述符列表、单边投递以及显式完成和中止处理，避免每次传输重建描述符。

> 该能力为跨节点 KV 缓存卸载提供更高效的传输机制，对分布式推理中的 KV 缓存管理和节点间数据搬运值得关注。

证据：[[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819)

## 值得扫一眼

- **Mooncake** · 新功能 — [Store] Add opt-in client-side raw DEFLATE KV codec with QAT backend
- **SGLang** · 新功能 — [Feat] [Intel] GLM-5.3-Flash: [2/N] Support sigmoid activation in fused_rmsnorm_gated_cpu
- **vLLM** · 新功能 — [Model] Add Muse Glimmer 1.5 support
- **vLLM** · 新功能 — [XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch
- **SGLang** · 性能优化 — [Perf] diffusion/magi2preview: Pipeline the Ulysses exchange over head groups

## DeepSeek 动态

- [DeepJIT] 新功能 · Add Extra User Metadata and Improve Cache Directory Hierarchy — DeepSeek 合并了新增额外用户元数据并改进缓存目录层级结构的改动。
- [3FS] 新功能 · feat(kvcache): support NVIDIA GPUDirect RDMA in the native SDK — DeepSeek 为原生 3FS KVCache SDK 新增 NVIDIA GPUDirect RDMA 支持，使存储节点可在 NVIDIA GPU 显存与存储之间直接传输 KV 块，无需经客户端主机内存中转。
- [DeepSpec] 新功能 · Allow retrying failed eval dataset conversions at the same output path — DeepSeek 提交 PR，允许在评测数据集转换失败后使用同一输出路径重试：转换时以独占方式打开输出文件，避免残留部分行或空文件导致重跑时报 FileExistsError。

完整关键动态（含在途）：[188](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6005 tokens · 输出 1939 tokens · 缓存命中 0 次。
