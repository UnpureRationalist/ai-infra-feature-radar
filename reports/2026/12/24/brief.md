# 2026-12-24 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-23 00:00 – 2026-12-24 00:00（Asia/Shanghai）
> 关键动态 206 条（已落地 55 / 在途 151）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Feat] [MLU] speculative: Support speculative decoding](https://github.com/sgl-project/sglang/pull/56749)
`SGLang` · 新功能 · 已落地

SGLang 为寒武纪 MLU 后端新增投机解码支持，覆盖 EAGLE、EAGLE3、STANDALONE 和原生多 token 预测（MTP），并扩展了 MLU 运行时与图支持。

> 投机解码是降低大模型推理延迟的关键技术，该改动使 MLU 硬件上的 MHA/MLA 模型也能使用这一加速路径，值得关注国产加速卡的推理部署能力。

证据：[[Feat] [MLU] speculative: Support speculative decoding](https://github.com/sgl-project/sglang/pull/56749)

### 2. [Support partial CUDA graphs and reduce eager CPU overhead for native TE MoE](https://github.com/NVIDIA/Megatron-LM/pull/10329)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 为原生 Transformer Engine MoE 后端支持部分 CUDA 图捕获（注意力、MoE 路由与预处理），并降低 eager 模式的 CPU 开销，同时让 NCCL EP 动态调整接收缓冲区大小。

> MoE 训练中路由与预处理常成为 CPU 瓶颈，部分 CUDA 图捕获可在保持动态 EP 通信的同时减少启动开销，对大规模 MoE 训练吞吐有实际意义。

证据：[Support partial CUDA graphs and reduce eager CPU overhead for native TE MoE](https://github.com/NVIDIA/Megatron-LM/pull/10329)

### 3. [[Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950)
`SGLang` · 新功能 · 已落地

SGLang 系列 PR 为 Intel Xeon（CPU AMX）启用 GLM-5.3-Flash，新增 Clamped SwiGLU 的 CPU 支持、KDA prefill 内核与 GDN/KDA 优化，并支持任意专家数（如 E=288）及优化 CPU MoE top-k 内核。

> 这组改动补齐了 GLM-5.3-Flash 在 Xeon CPU 上的关键算子与 MoE 路由能力，对 CPU 推理部署和国产/通用服务器场景的模型支持有实际价值。

证据：[[Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950)；[[Feat] [Intel] GLM-5.3-Flash: [5/N] Support KDA prefill and optimize GDN/KDA on CPU](https://github.com/sgl-project/sglang/pull/60096)；[[Feat] [Intel] GLM-5.3-Flash: [6/N] Support arbitrary num_experts and optimize CPU MoE top-k kernels](https://github.com/sgl-project/sglang/pull/60438)

## 值得扫一眼

- **SGLang** · 新功能 — [Feat] [NPU] deepseek-v4.1: Support encoder and decoder SWA bounded replay for A5
- **SGLang** · 新功能 — [Feat] mem_cache: Read KV pages from a peer engine over NVLink
- **vLLM** · 性能优化 — [Perf][KV Offload] Overlap preemption spills with model execution
- **SGLang** · 新功能 — [Feat] moe: Add Mooncake Elastic EP scale-down and fault polling support
- **SGLang** · 新功能 — [Feat] [NPU] GLM-5.3-Flash: Add model support and route DSA attention path on Ascend

## DeepSeek 动态

- [deepseek-harness] Release · v0.4.0-alpha.1 — DeepSeek 发布 v0.4.0-alpha.1，新增按任务选择辅助模型、工作区多本地目录配置，并改进 CUA 键鼠操作、MCP 服务器导入与文档预览体验。
- [deepseek-harness] Release · v0.3.0-rc.5 — DeepSeek 发布 v0.3.0-rc.5，优化 pwsh 工具的参数兼容性，允许省略 description 参数直接执行命令，并改进前台命令超时转入后台时的状态显示。
- [3FS] 新功能 · feat(webui): add Prometheus metrics exposition endpoint — Adds GET /api/v1/metrics to hf3fs-webui, exposing cached 3FS cluster health in Prometheus text exposition format 0.0.4 so operators can scrape the WebUI with an existing Prometheus setup instead of polling the JSON API.…

完整关键动态（含在途）：[206](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6729 tokens · 输出 2058 tokens · 缓存命中 0 次。
