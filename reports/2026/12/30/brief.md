# 2026-12-30 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-29 00:00 – 2026-12-30 00:00（Asia/Shanghai）
> 关键动态 236 条（已落地 50 / 在途 186）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Perf] [NVIDIA] qsa: Add an SM90 tile-union sparse prefill kernel for Qwen4-35B-A3B](https://github.com/sgl-project/sglang/pull/55526)
`SGLang` · 性能优化 · 已落地

SGLang 为 Qwen4-35B-A3B 的稀疏注意力层新增 SM90 tile-union 稀疏 prefill kernel，替代原先每行独立 gather 的 Triton 实现。

> 该 kernel 针对稀疏注意力 prefill 的 L2 gather 瓶颈，对长上下文稀疏注意力推理性能有直接价值。

证据：[[Perf] [NVIDIA] qsa: Add an SM90 tile-union sparse prefill kernel for Qwen4-35B-A3B](https://github.com/sgl-project/sglang/pull/55526)

### 2. [[Feat] [NVIDIA] moe: FlashInfer CUTLASS MoE for W4AFP8 on SM90](https://github.com/sgl-project/sglang/pull/40538)
`SGLang` · 新功能 · 已落地

SGLang 在 SM90 上接入 FlashInfer CUTLASS MoE，支持 W4AFP8 量化权重与 FP8 激活，用于 GLM-5.2-W4AFP8 等模型的 routed experts。

> 为 W4AFP8 MoE 推理提供新的高性能后端，并可在 2k–64k token 范围内替代原生 CUTLASS W4A8 kernel。

证据：[[Feat] [NVIDIA] moe: FlashInfer CUTLASS MoE for W4AFP8 on SM90](https://github.com/sgl-project/sglang/pull/40538)

### 3. [[Perf] [SM90] ergo: optimize 1.1T MXFP4 inference (Humming W4A16 MoE + SM90 fused norm)](https://github.com/sgl-project/sglang/pull/57844)
`SGLang` · 性能优化 · 已落地

SGLang 针对 Amazon Ergo 1.1T MXFP4 模型优化 SM90 推理，引入 Humming W4A16 MoE 与 SM90 fused norm，并配合 marlin MoE 后端和 EP8 配置。

> 展示了超大 MoE 模型在 Hopper 上的量化推理优化路径，对 1T 级模型部署和吞吐优化有参考价值。

证据：[[Perf] [SM90] ergo: optimize 1.1T MXFP4 inference (Humming W4A16 MoE + SM90 fused norm)](https://github.com/sgl-project/sglang/pull/57844)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] [CPU] moe: Optimize INT4/MXFP4/FP8 quantized MoE prefill scheduling, Stage 2 pre-unpack, and epilogue
- **SGLang** · 性能优化 — [Perf] [NVIDIA] attention: Faster FP4 LiteTopK prefill indexer with two groups per SM and banked candidate emission
- **SGLang** · 性能优化 — [Perf] [NVIDIA] gemm: Add Blackwell SM10x small-M W8A8 UE8M0 block-FP8 GEMV and expand dense W8A16 support
- **SGLang** · 新功能 — [Feat] hicache: expose hybrid Mooncake TP layouts and reuse DSA index pages
- **SGLang** · 新功能 — [Feat] [NPU] megamoe: Fuse shared experts and optimize GLM-5.3-Flash prefill with FlashKDA

## DeepSeek 动态

- [deepseek-harness] Release · v0.4.0-rc.2 — 中文 | English

问题修复
write、apply_patch 等工具新建文件操作改为使用 0644 权限代替原有造成读取限制的 0600 权限。 @tianyicui
修复已结束、手动停止的轮次在特定结果下可能不显示分叉按钮的问题。 @liukx0205

Bug Fixes
New files created via write, apply_patch, and similar tools now use 0644 in…
- [deepseek-harness] Release · v0.4.1-alpha.1 — DeepSeek 发布 v0.4.1-alpha.1，升级自动权限审查模式，将五种会话模式简化为智能体模式，并改进 Markdown 排版、错误提示本地化、子智能体模型选择与 Computer Use 开关等体验。
- [DeepGEMM] 新功能 · perf(sm90): add per-tile ETAP operand swap for short grouped FP8 tails — DeepSeek 为 SM90 1D2D M-grouped 连续 FP8 GEMM 新增按 tile 的 ETAP 风格操作数交换快速路径，针对 1..64 有效行的短尾 tile 使用 B @ A^T 计算，覆盖 MGroupedContiguous 与 MGroupedContiguousWithPsumLayout。

## Strata 动态

- Release · Strata 0.2.45 — Strata 发布 0.2.45（引擎 0.1.97），包含对 Tencent Hy4.1-Flash 的四厂商速度与可靠性重写、重新设计的桌面应用、Strata Harness 0.4.0、内置四阶段基准测试与离线分享卡片、下载与镜像故障转移加固以及 Windows WinGet 支持。
- 新功能 · [Engine] Allow a screenshot size limit for Glimmer CPU vision — Problem and result

Limiting Glimmer's CPU vision threads still leaves the reader with a full-size screenshot. On the serving path a 1200×700 PNG reached the reader at 1200×700.…
- 新功能 · [Engine] serve: add --engine-launcher to wrap the engine command — Problem and result

The engine cannot be profiled from launch today. Wrapping the server
(rocprofv3 --kernel-trace -- serve/server.py ...) profiles only the Python
process — observed: the resulting trace is empty of engi…

完整关键动态（含在途）：[236](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6530 tokens · 输出 2059 tokens · 缓存命中 0 次。
