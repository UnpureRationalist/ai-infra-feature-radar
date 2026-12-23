# 2026-12-21 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-20 00:00 – 2026-12-21 00:00（Asia/Shanghai）
> 关键动态 140 条（已落地 20 / 在途 120）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[recipes] Add Qwen3.5-VL native SFT and mock-data pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10760)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 新增多组原生多模态训练配方，包括 Qwen3.5-VL 的 SFT 与预训练配方、Inkling 2 Small 图文 SFT、Muse 图文 SFT/预训练以及 Gemma 4 VL 26B-A4B SFT 配方，均基于 VLM forward step 并可从 Megatron Bridge 迁移运行。

> 这些配方为多种 VLM 提供了开箱即用的原生训练配置，便于工程师直接复现和扩展多模态训练负载。

证据：[[recipes] Add Qwen3.5-VL native SFT and mock-data pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10760)；[[recipes] Add the Inkling 2 Small image-text SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10731)；[[recipes] Add Muse image-text SFT and pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10762)；[[recipes] Add Gemma 4 VL 26B-A4B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10732)

### 3. [[Feat] function_call: Support tools + response_format=json_schema via generic OrFormat structural tag](https://github.com/sgl-project/sglang/pull/59436)
`SGLang` · 新功能 · 已落地

SGLang 新增通用 OrFormat 结构化标签，使 function_call 场景可以同时支持 tools 与 response_format=json_schema/json_object，修复此前组合使用时工具调用约束被丢弃或请求失败的问题。

> 对需要同时约束工具调用和 JSON 输出的推理服务，这能避免模型无法发出工具调用或被迫编造答案，提升结构化输出与工具调用的兼容性。

证据：[[Feat] function_call: Support tools + response_format=json_schema via generic OrFormat structural tag](https://github.com/sgl-project/sglang/pull/59436)

### 7. [[Recipe] Add meta-models/Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75897)
`vLLM` · 模型/功能支持 · 已落地

vLLM 为 Meta 的 Muse-Glimmer-1.5-30B 视觉语言模型新增 recipe，并补充 RTX 4090、RTX 5090、RTX Pro 6000 与 DGX Spark 的 NVFP4 部署配置，默认启用 DFlash2 投机解码并限制视频输入。

> 该模型支持 1M token 上下文和多种量化格式，recipe 直接给出消费级与工作站 GPU 的可用配置，便于工程师快速部署和评估长上下文多模态推理。

证据：[[Recipe] Add meta-models/Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75897)；[[Recipe] Add RTX 4090 to NVFP4 for Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75957)；[[Recipe] Add RTX 5090 / RTX Pro 6000 and default DGX Spark to NVFP4 for Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75925)

## 值得扫一眼

- **SGLang** · 新功能 — [Feat] scheduler: Add opt-in ignore_stop_in_reasoning (Anthropic default) with exact stop trim
- **Mooncake** · 性能优化 — [Perf][PG] Coalesce collective peer-slice copies and respect activeRanks
- **SGLang** · 性能优化 — [Perf] diffusion/zimage: Reuse refined captions during eager denoising
- **SGLang** · 性能优化 — [Perf] diffusion: Reduce eager dispatch, Triton launch and Anima LoRA overhead
- **SGLang** · 性能优化 — [Perf] disagg: Build NIXL copy ranges from NumPy runs

## DeepSeek 动态

- [DeepEP] 新功能 · Allow calling get_comm_stream without a buffer — DeepSeek 的 deep_ep.comm.get_comm_stream() 将原本必需但未使用的 buffer 参数改为可选，同时保留 EPBuffer 和 EngramBuffer 的现有方法。
- [DeepGEMM] 新功能 · Add empty-dimension early return to einsum("bmk,bnk->mn") — 为 DeepSeek 的 einsum("bmk,bnk->mn") 入口新增空维度提前返回逻辑，与其他三个 einsum 入口保持一致，修复 m/n 为 0 时因除零触发 SIGFPE 导致宿主进程崩溃的问题。

完整关键动态（含在途）：[140](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 7387 tokens · 输出 1850 tokens · 缓存命中 0 次。
