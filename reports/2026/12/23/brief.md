# 2026-12-23 · Infra Feature Radar

> 追踪窗口：2026-12-22 00:00 – 2026-12-23 00:00（Asia/Shanghai）
> 扫描 PR 1000 条 / Release 1 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 237 条追踪候选 · 已落地/发布 49 条 · 新提案 188 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 0 · PR 2

### 值得看的 PR

- **0.61** [[Bucket] Support BF16 RDMA reduce-scatter on SM90 / 支持 SM90 上的 BF16 RDMA ReduceScatter](https://github.com/deepseek-ai/DeepEP/pull/871) — DeepEP · 为 SM90（Hopper）上的纯 RDMA 通信组实现 BF16 RDMA reduce-scatter，将 32 字节向量拆分为两次 16 字节访问，并实现带 NaN 处理的随机舍入。
- **0.59** [Add support for per-compile extra disk cache metadata](https://github.com/deepseek-ai/DeepJIT/pull/62) — DeepJIT · 为每次编译增加额外的磁盘缓存元数据支持。

## 已落地 / 新发布

### 1. [[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852)
`SGLang` · 已合入 · @mickqian · 量化、Kernel/编译、模型/架构

**综合 0.91**（规则 0.97 / LLM 0.80）

> 新增多模态实时动作模型的原生推理与混合精度加载路径，对多模态服务部署和量化权重加载流程有直接参考价值。

**摘要**：为 SGLang 原生支持 Amazon-FAR Ora 实时 Omni Action 模型，覆盖 Qwen3.5-9B 混合 Gated DeltaNet/Full-Attention VLM 与 DFlash2 drafter 的六个官方 checkpoint，并新增混合精度权重加载（FP8 行级展开、NVFP4 AWQ MLP 保留原生 ModelOptFp4LinearMethod）。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / Kernel/编译；22 评论 / 0 reaction；改动：56 files, +2874/-124；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/59852) · [Files changed](https://github.com/sgl-project/sglang/pull/59852/files)

### 2. [[recipes] Add native LoRA recipes for 11 model families](https://github.com/NVIDIA/Megatron-LM/pull/10815)
`Megatron-LM` · 已合入 · @kamran-nvidia · 训练系统

**综合 0.89**（规则 0.93 / LLM 0.80）

> 把 LoRA 微调纳入原生 recipe 体系，便于大规模训练中复用现有并行与数据流水线，降低 PEFT 接入成本。

**摘要**：为 Megatron Bridge 的 11 个模型家族新增 41 个原生 LoRA PEFT recipe，在冻结基座 checkpoint 上训练 adapter，并沿用 Bridge 的数据、packing、优化器、精度与并行配置。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：训练系统；19 评论 / 0 reaction；改动：28 files, +4364/-175；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/10815) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/10815/files)

### 3. [[Feat] [NPU] moe: fast prep path for Ascend MegaMoE ascendc kernel](https://github.com/sgl-project/sglang/pull/58266)
`SGLang` · 已合入 · @MatsueYu · 量化、Kernel/编译、RL/后训练

**综合 0.88**（规则 0.88）

**摘要**：On arch22 every MegaMoE layer currently re-sanitizes the top-k ids/weights, pads rows up to the EP buffer capacity, and rebuilds an active-row mask.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / Kernel/编译；18 评论 / 0 reaction；改动：6 files, +608/-8；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/58266) · [Files changed](https://github.com/sgl-project/sglang/pull/58266/files)

### 4. [feat(inference): expose chat rendering and reply building as ChatRenderer](https://github.com/NVIDIA/Megatron-LM/pull/9579)
`Megatron-LM` · 已合入 · @lauradang · 训练系统、RL/后训练、推理/服务

**综合 0.88**（规则 0.88）

**摘要**：What does this PR do?

This PR moves the code that turns a chat request into prompt tokens, and the model's output tokens back into a chat reply, out of the /v1/chat/completions HTTP handler and into a public ChatRendere…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：训练系统 / RL/后训练；13 评论 / 0 reaction；改动：6 files, +1843/-1068；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/9579) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/9579/files)

### 5. [[ARM CPU] Optimize MoE combine and update compilation config](https://github.com/vllm-project/vllm/pull/71769)
`vLLM` · 已合入 · @sanketkaleoss · Kernel/编译、推理/服务、模型/架构

**综合 0.87**（规则 0.87）

**摘要**：Overview
Improve CPU MoE inference performance by fusing the expert-output combine in
dynamic_4bit_int_moe_cpu.
Make the Inductor cpp.dynamic_threads setting runtime-configurable by preserving
explicitly supplied values.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 推理/服务；16 评论 / 1 reaction；改动：3 files, +116/-12；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/71769) · [Files changed](https://github.com/vllm-project/vllm/pull/71769/files)

## 新提案 / 进行中

- **0.77** [[perf] Add whole_matrix GTP routed-expert placement for comm-free Muon step](https://github.com/NVIDIA/Megatron-LM/pull/10939) — Megatron-LM · 新 PR — 为 routed-expert 的 GTP 权重新增可选的 whole_matrix 存储布局（默认仍为 row_shard），按 expert 轴分配完整矩阵，使 Muon 优化器步骤无需通信。
- **0.76** [[Perf] [AMD] glm5: Speed up MXFP4 decode and bring up GLM-5.3 for gfx950](https://github.com/sgl-project/sglang/pull/60283) — SGLang · 新 PR — 在 MI355X 上支持 GLM-5.3 MXFP4（block-FP8 attention 与 indexer），并优化 GLM-5.2 MXFP4 decode：MTP draft 改用目标精度、为 q_b_proj/o_proj/fused_qkv_a_proj_with_mqa 补充调优 GEMM 行，并让 GLM-5.3 复用 DCP 快速路径。
- **0.76** [[Feat] mistral_large_5: Support Mistral 5 (Nano & Flash) on Nemotron Shortcut with Sparse MQA, MX experts & fused kernels](https://github.com/sgl-project/sglang/pull/60501) — SGLang · 新 PR — 在 Nemotron Shortcut 架构上支持 Mistral 5（Nano & Flash），包含 Sparse MQA、MX experts 与融合 kernel，属于 Mistral 5 上游支持的第 3 阶段。
- **0.76** [[Feat] mistral_large_5: Enable HiCache L2/L3, Direct Linker, and PD disaggregation for Sparse MQA](https://github.com/sgl-project/sglang/pull/60503) — SGLang · 新 PR — 移除 SparseMqaTokenToKVPool 上对 HiCache 和 PD 分离的限制，使 Mistral 5 Nano/Flash 的 Sparse MQA 支持 HiCache L2（Host DRAM）/L3（远端存储）、Direct External Linker 以及 Mooncake/NIXL PD 分离。
- **0.71** [[Perf] Speed up streaming tool-call parsing in Hermes2ProToolParser](https://github.com/vllm-project/vllm/pull/76679) — vLLM · 新 PR — The streaming tool-call path in Hermes2ProToolParser recompiles two regex literals on every buffered token, runs json.loads() on the whole growing buffer via is_complete_json (O(n²) per tool call), and partial_tag_overla…
- **0.71** [[Perf] mem_cache: Skip inactive decode checkpoints and streamline state write tracking](https://github.com/sgl-project/sglang/pull/60386) — SGLang · 新 PR — This PR is part of a stack (oldest at bottom):
#60389
-> #60386

Most unified decode steps do not cross a recurrent-state checkpoint. Preparing destinations and recording them as writes on every step adds scheduler work…
- **0.71** [[Perf] gdn: Refresh unified decode state and checkpoint indices inside CUDA graphs](https://github.com/sgl-project/sglang/pull/60389) — SGLang · 新 PR — This PR is part of a stack (oldest at bottom):
-> #60389
#60386

Unified GDN decode currently launches a state gather, translates checkpoint destinations and copies query offsets before each graph replay.…
- **0.71** [feat(dsa): Keep indexer LayerNorm and RoPE in FP32 on request](https://github.com/NVIDIA/Megatron-LM/pull/10928) — Megatron-LM · 新 PR — What does this PR do?

Add dsa_indexer_rope_fp32 (default False) to preserve query and key precision through LayerNorm, RoPE and optional Hadamard rotation. Round operands at the BF16 cuDNN scoring and loss boundaries.…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | SGLang | 已合入 | [[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | 0.91 | 0.80 | 22 | 56 files, +2874/-124 |
| 2 | Megatron-LM | 已合入 | [[recipes] Add native LoRA recipes for 11 model families](https://github.com/NVIDIA/Megatron-LM/pull/10815) | 0.89 | 0.80 | 19 | 28 files, +4364/-175 |
| 3 | SGLang | 已合入 | [[Feat] [NPU] moe: fast prep path for Ascend MegaMoE ascendc kernel](https://github.com/sgl-project/sglang/pull/58266) | 0.88 | — | 18 | 6 files, +608/-8 |
| 4 | Megatron-LM | 已合入 | [feat(inference): expose chat rendering and reply building as ChatRenderer](https://github.com/NVIDIA/Megatron-LM/pull/9579) | 0.88 | — | 13 | 6 files, +1843/-1068 |
| 5 | vLLM | 已合入 | [[ARM CPU] Optimize MoE combine and update compilation config](https://github.com/vllm-project/vllm/pull/71769) | 0.87 | — | 16 | 3 files, +116/-12 |
| 6 | SGLang | 已合入 | [[Perf] [NVIDIA] minimax-m3: Serve the SM90 FP8-KV sparse prefill on its dense paths](https://github.com/sgl-project/sglang/pull/55242) | 0.86 | 0.80 | 23 | 6 files, +749/-157 |
| 7 | SGLang | 已合入 | [[Feat] hicache: Stream oversized buffer_only storage restores in chunks](https://github.com/sgl-project/sglang/pull/54882) | 0.86 | 0.80 | 22 | 6 files, +2509/-95 |
| 8 | SGLang | 已合入 | [[Feat] [NPU] dcp: Support Kimi K3.1](https://github.com/sgl-project/sglang/pull/51689) | 0.85 | — | 6 | 15 files, +576/-70 |
| 9 | SGLang | 已合入 | [[Perf] diffusion: Add SM100 FlashInfer cute-dsl FMHA backend and B200 hybrid routing](https://github.com/sgl-project/sglang/pull/59780) | 0.85 | 0.80 | 9 | 9 files, +2762/-104 |
| 10 | vLLM | 已合入 | [[Feature][LoRA][MoE] Expert LoRA for Humming MoE experts](https://github.com/vllm-project/vllm/pull/71003) | 0.85 | — | 6 | 14 files, +411/-142 |
| 11 | SGLang | 已合入 | [[Perf] spec: Fuse DMTP BF16 RoPE, T1 sampling and draft preparation](https://github.com/sgl-project/sglang/pull/60312) | 0.85 | — | 4 | 13 files, +1270/-48 |
| 12 | Mooncake | 已合入 | [[Perf][TENT] Lighten the per-request work of RDMA submit and free](https://github.com/kvcache-ai/Mooncake/pull/6462) | 0.83 | — | 12 | 4 files, +216/-27 |
| 13 | SGLang | 已合入 | [[Perf] multimodal: Share NumPy image M-RoPE with token-space Qwen strategy](https://github.com/sgl-project/sglang/pull/60164) | 0.83 | — | 7 | 4 files, +102/-144 |
| 14 | SGLang | 已合入 | [[Perf] [NVIDIA] dflash: Reuse shared CUDA graph capture stream in DFlashAuxGraphRunner](https://github.com/sgl-project/sglang/pull/57369) | 0.82 | — | 17 | 2 files, +33/-1 |
| 15 | vLLM | 已合入 | [[Kernel] Share one support check across the linear kernel selectors](https://github.com/vllm-project/vllm/pull/76558) | 0.81 | — | 5 | 3 files, +91/-137 |
| 16 | SGLang | 已合入 | [[Perf] [AMD] Z-Image: Fold RoPE into the fused QK norm call on ROCm](https://github.com/sgl-project/sglang/pull/50793) | 0.81 | — | 8 | 2 files, +219/-5 |
| 17 | vLLM | 已合入 | [[Model] Support auxiliary hidden states in Nemotron Shortcut](https://github.com/vllm-project/vllm/pull/74756) | 0.81 | — | 5 | 5 files, +119/-21 |
| 18 | vLLM | 已合入 | [[Perf][Qwen3.5] Quantize MXFP8 inside FlashInfer's fused all-reduce norm](https://github.com/vllm-project/vllm/pull/76590) | 0.79 | — | 7 | 2 files, +20/-13 |
| 19 | SGLang | 已合入 | [[Perf] [NPU] qwen3.8-flash-next: Optimize sparse attention and prefill on A3](https://github.com/sgl-project/sglang/pull/52107) | 0.79 | 0.60 | 9 | 25 files, +1799/-168 |
| 20 | SGLang | 已合入 | [[Feat] nemotron_shortcut: Offload SDSA index keys through HiCache](https://github.com/sgl-project/sglang/pull/58106) | 0.79 | 0.60 | 20 | 12 files, +474/-22 |
| 21 | Megatron-LM | 已合入 | [Add gradient fan-in for the MoE input and attention residual gradients](https://github.com/NVIDIA/Megatron-LM/pull/9522) | 0.79 | 0.60 | 20 | 10 files, +895/-6 |
| 22 | SGLang | 已合入 | [[Feat] scheduler: Expose connected ZMQ sockets on SchedulerIpcChannels](https://github.com/sgl-project/sglang/pull/56066) | 0.79 | — | 5 | 2 files, +136/-22 |
| 23 | SGLang | 已合入 | [[Perf] [NVIDIA] gdn: Tune SM120 verify V-tiles and fuse lossless tuple commit](https://github.com/sgl-project/sglang/pull/57301) | 0.79 | 0.60 | 12 | 4 files, +473/-78 |
| 24 | SGLang | 已合入 | [[Perf] [NPU] MTP: Eliminate two sequence-length D2H transfers during prefill](https://github.com/sgl-project/sglang/pull/56494) | 0.79 | — | 6 | 2 files, +67/-8 |
| 25 | Megatron-LM | 已合入 | [Add batched input staging for the full-iteration CUDA graph](https://github.com/NVIDIA/Megatron-LM/pull/9520) | 0.78 | 0.60 | 18 | 8 files, +1032/-25 |
| 26 | SGLang | 已合入 | [[Perf] dsa: Reuse compiled CuTe paged MQA logits across workers](https://github.com/sgl-project/sglang/pull/59383) | 0.78 | — | 7 | 2 files, +39/-1 |
| 27 | vLLM | 已合入 | [[Quantization][Humming] Support QuantizedActivation fusion for Humming linears and Qwen3.5 norms](https://github.com/vllm-project/vllm/pull/76110) | 0.78 | 0.60 | 9 | 16 files, +705/-180 |
| 28 | SGLang | 已合入 | [[Feat] [AMD] deterministic: Allow the dsa attention backend for GLM-5.3-Flash on gfx950](https://github.com/sgl-project/sglang/pull/50078) | 0.78 | 0.60 | 18 | 9 files, +294/-10 |
| 29 | vLLM | 已合入 | [[Recipe] GLM-5.3: add Hygon Channel INT4 W4A8 on BW1100 (DTK 26.10)](https://github.com/vllm-project/vllm/pull/76688) | 0.77 | — | 4 | 1 files, +123/-0 |
| 30 | Megatron-LM | 新 PR | [[perf] Add whole_matrix GTP routed-expert placement for comm-free Muon step](https://github.com/NVIDIA/Megatron-LM/pull/10939) | 0.77 | 0.80 | 16 |  |
| 31 | Mooncake | 已合入 | [[Perf][TENT] Free a batch its last poll found terminal without polling again](https://github.com/kvcache-ai/Mooncake/pull/6463) | 0.76 | — | 5 |  |
| 32 | SGLang | 新 PR | [[Perf] [AMD] glm5: Speed up MXFP4 decode and bring up GLM-5.3 for gfx950](https://github.com/sgl-project/sglang/pull/60283) | 0.76 | 0.80 | 15 |  |
| 33 | SGLang | 已合入 | [[Perf] [NPU] dcp: Replicate Q for dense MLA and DSA decode and verification](https://github.com/sgl-project/sglang/pull/57933) | 0.76 | — | 4 |  |
| 34 | SGLang | 已合入 | [[Perf] [NVIDIA] moe: Add SM100/SM103 JIT MXFP4 prefill MoE kernel behind SGLANG_USE_CUDA_MXFP4_PREFILL_MOE](https://github.com/sgl-project/sglang/pull/59662) | 0.76 | — | 3 |  |
| 35 | SGLang | 已合入 | [[Perf] diffusion: Optimize LingBot-Video modulation kernel, RoPE caching, and offload prefetch](https://github.com/sgl-project/sglang/pull/60009) | 0.76 | — | 3 |  |
| 36 | SGLang | 已合入 | [[Perf] trtllm_mha: Translate unified decode page tables inside CUDA graphs](https://github.com/sgl-project/sglang/pull/60342) | 0.76 | — | 3 |  |
| 37 | SGLang | 已合入 | [[Feat] mem_cache: Add sub_allocators property to SWATokenToKVPoolAllocator](https://github.com/sgl-project/sglang/pull/60390) | 0.76 | — | 3 |  |
| 38 | SGLang | 新 PR | [[Feat] mistral_large_5: Support Mistral 5 (Nano & Flash) on Nemotron Shortcut with Sparse MQA, MX experts & fused kernels](https://github.com/sgl-project/sglang/pull/60501) | 0.76 | 0.80 | 10 |  |
| 39 | vLLM | 已合入 | [[Model] Support FP8 indexer in Nemotron Shortcut](https://github.com/vllm-project/vllm/pull/74891) | 0.76 | — | 3 |  |
| 40 | SGLang | 新 PR | [[Feat] mistral_large_5: Enable HiCache L2/L3, Direct Linker, and PD disaggregation for Sparse MQA](https://github.com/sgl-project/sglang/pull/60503) | 0.76 | 0.80 | 9 |  |
| 41 | SGLang | 已合入 | [[Perf] mamba: Use tensor views for SSD state reshaping](https://github.com/sgl-project/sglang/pull/56382) | 0.75 | — | 3 |  |
| 42 | vLLM | 已合入 | [[Perf][Parser] Stop compiling unused regexes for lexer terminals](https://github.com/vllm-project/vllm/pull/75382) | 0.75 | — | 2 |  |
| 43 | SGLang | 已合入 | [[Perf] [CPU] cpu-kernels: Unify fast FP8-to-BF16 conversion and optimize exact LUT path](https://github.com/sgl-project/sglang/pull/60220) | 0.75 | — | 2 |  |
| 44 | SGLang | 已合入 | [[Perf] scheduler: Reduce per-request CPU work in decode result processing](https://github.com/sgl-project/sglang/pull/60341) | 0.75 | — | 2 |  |
| 45 | SGLang | Release | [v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | 0.75 | — | 0 |  |
| 46 | vLLM | 已合入 | [[Perf][Kernel] LUT-B SM107: relinquish the TMEM allocation permit right after alloc](https://github.com/vllm-project/vllm/pull/76255) | 0.74 | — | 5 | 1 files, +2/-3 |
| 47 | SGLang | 已合入 | [[Perf] [AMD] quantization: Use value-only FP8 amax reduction](https://github.com/sgl-project/sglang/pull/57262) | 0.74 | — | 2 |  |
| 48 | SGLang | 已合入 | [[Perf] diffusion: Support non-uniform Ulysses head-group pipelining and SM100 >=4-head grouping](https://github.com/sgl-project/sglang/pull/59781) | 0.73 | — | 1 |  |
| 49 | SGLang | 已合入 | [[Feat] [Ascend] diffusion: :sparkles: Support BreakableNPUGraph on Ascend NPU](https://github.com/sgl-project/sglang/pull/54569) | 0.72 | — | 1 |  |
| 50 | NIXL | 已合入 | [NIXLBENCH: Make the etcd message poll interval configurable](https://github.com/ai-dynamo/nixl/pull/3006) | 0.72 | — | 14 |  |
| 51 | vLLM | 新 PR | [[Perf] Speed up streaming tool-call parsing in Hermes2ProToolParser](https://github.com/vllm-project/vllm/pull/76679) | 0.71 | — | 6 |  |
| 52 | SGLang | 新 PR | [[Perf] mem_cache: Skip inactive decode checkpoints and streamline state write tracking](https://github.com/sgl-project/sglang/pull/60386) | 0.71 | — | 5 |  |
| 53 | SGLang | 新 PR | [[Perf] gdn: Refresh unified decode state and checkpoint indices inside CUDA graphs](https://github.com/sgl-project/sglang/pull/60389) | 0.71 | — | 5 |  |
| 54 | Megatron-LM | 新 PR | [feat(dsa): Keep indexer LayerNorm and RoPE in FP32 on request](https://github.com/NVIDIA/Megatron-LM/pull/10928) | 0.71 | — | 7 |  |
| 55 | PyTorch | 新 PR | [[nn] Add output dtype support to one_hot](https://github.com/pytorch/pytorch/pull/210659) | 0.71 | — | 7 |  |
| 56 | SGLang | 已合入 | [[Perf] scheduler: Batch linker ingress probes for session labels](https://github.com/sgl-project/sglang/pull/60117) | 0.70 | — | 0 |  |
| 57 | PyTorch | 新 PR | [[functionalization][1/4] Add built-in proxy-only decomposition registry](https://github.com/pytorch/pytorch/pull/210607) | 0.70 | — | 5 |  |
| 58 | vLLM | 新 PR | [[KV Offload] Add row-structured NIXL regions](https://github.com/vllm-project/vllm/pull/76826) | 0.69 | — | 4 |  |
| 59 | vLLM | 新 PR | [[Perf][GLM-5.3-Flash] Avoid materializing K-pool prefill windows on NVIDIA](https://github.com/vllm-project/vllm/pull/76881) | 0.69 | — | 4 |  |
| 60 | SGLang | 新 PR | [[Feat] logprob: Carry named prompt columns from input candidate selectors to meta_info](https://github.com/sgl-project/sglang/pull/60363) | 0.69 | 0.60 | 12 |  |
| 61 | SGLang | 新 PR | [[Perf] [NPU] decode-graph: Capture the target-verify metadata glue graph on NPU](https://github.com/sgl-project/sglang/pull/60461) | 0.69 | — | 4 |  |
| 62 | SGLang | 新 PR | [[Feat] [Intel] add prefill_max_seq_len to cpu graph](https://github.com/sgl-project/sglang/pull/60504) | 0.69 | — | 4 |  |
| 63 | SGLang | 已合入 | [[Perf] [NVIDIA] kernels/gemm: Skip zero-byte CUTLASS workspaces on SM90](https://github.com/sgl-project/sglang/pull/59485) | 0.69 | — | 0 |  |
| 64 | SGLang | 新 PR | [[Perf] multimodal: Reduce event-loop yields and packaging overhead in token-space processor](https://github.com/sgl-project/sglang/pull/60527) | 0.69 | — | 3 |  |
| 65 | SGLang | 新 PR | [[Perf] multimodal: Add per-image preprocess cache with single-flight for token-space processor](https://github.com/sgl-project/sglang/pull/60351) | 0.69 | 0.60 | 10 |  |
| 66 | PyTorch | 新 PR | [[nn] Restore NumPy and 0-D Tensor scalar support in Softmax, LogSoftmax, and HuberLoss](https://github.com/pytorch/pytorch/pull/210711) | 0.69 | — | 4 |  |
| 67 | vLLM | 新 PR | [[Feat][ROCm] Implement get_all_gpu_pci_bus_ids for ROCm platform](https://github.com/vllm-project/vllm/pull/76539) | 0.69 | — | 3 |  |
| 68 | vLLM | 新 PR | [[Perf] Add SM100 skinny GEMM plans for Muse Spark](https://github.com/vllm-project/vllm/pull/76560) | 0.69 | — | 3 |  |
| 69 | vLLM | 新 PR | [[Perf][Qwen4Exp] Tune SM90 FP8 launch config for QSA decode indexer](https://github.com/vllm-project/vllm/pull/76700) | 0.69 | — | 3 |  |
| 70 | SGLang | 新 PR | [[Perf] mistral_large_5: Enable text prefill BCG and Sparse MQA draft-extend CUDA graphs](https://github.com/sgl-project/sglang/pull/60502) | 0.69 | 0.60 | 9 |  |
| 71 | SGLang | 新 PR | [[Feat] [Ascend] Adapt Hy4-Flash (IndexPool, Learnable Sink, iHC, Engram, MoE) for Ascend NPU](https://github.com/sgl-project/sglang/pull/60347) | 0.68 | — | 3 |  |
| 72 | SGLang | 新 PR | [[Perf] deepseek-v4.1: Enable --mm-enable-dp-encoder for data-parallel image encoding](https://github.com/sgl-project/sglang/pull/60534) | 0.68 | — | 3 |  |
| 73 | vLLM | 新 PR | [[Rust Frontend] Log received and added requests under --enable-log-requests](https://github.com/vllm-project/vllm/pull/76464) | 0.68 | — | 2 |  |
| 74 | vLLM | 新 PR | [[Perf][EPLB] Use `cpu_all_reduce_` for the NIXL post-read barrier](https://github.com/vllm-project/vllm/pull/76566) | 0.68 | — | 2 |  |
| 75 | NIXL | 新 PR | [[1/3] Add backend fault configuration and one-shot rule evaluation](https://github.com/ai-dynamo/nixl/pull/3020) | 0.68 | — | 5 |  |
| 76 | NIXL | 新 PR | [feat(ucx): support opt-in dedicated target workers for parallel incoming transfers](https://github.com/ai-dynamo/nixl/pull/3031) | 0.68 | — | 5 |  |
| 77 | PyTorch | 新 PR | [Add deterministic CUDA backward kernel for antialiased bilinear interpolation](https://github.com/pytorch/pytorch/pull/210696) | 0.68 | — | 3 |  |
| 78 | TransformerEngine | 新 PR | [Allow eager BF16 NCCL EP callers to request pinned host expert counts](https://github.com/NVIDIA/TransformerEngine/pull/4171) | 0.68 | — | 1 |  |
| 79 | Mooncake | 新 PR | [[Perf][Store] Hash the sketch key once and mask power-of-two widths](https://github.com/kvcache-ai/Mooncake/pull/6779) | 0.68 | — | 3 |  |
| 80 | Mooncake | 新 PR | [[Perf][Store] Isolate ObjectRoute read-only header and shard publication counters](https://github.com/kvcache-ai/Mooncake/pull/6783) | 0.68 | — | 3 |  |
| 81 | Mooncake | 新 PR | [[Perf][TE] Move RDMA verbs and endpoint destruction outside endpoint_map_lock_](https://github.com/kvcache-ai/Mooncake/pull/6803) | 0.68 | — | 3 |  |
| 82 | vLLM | 新 PR | [[Perf][KV Offload] Route small copies to Triton within mixed-size canonical load batches](https://github.com/vllm-project/vllm/pull/76729) | 0.67 | — | 2 |  |
| 83 | NIXL | 新 PR | [[3/3] Add the opt-in backend fault-injection proxy](https://github.com/ai-dynamo/nixl/pull/3022) | 0.67 | — | 4 |  |
| 84 | SGLang | 新 PR | [[Perf] activation: Add JIT unary kernels for NewGELU and QuickGELU](https://github.com/sgl-project/sglang/pull/60297) | 0.67 | — | 2 |  |
| 85 | SGLang | 新 PR | [[Perf] vision_rope: Vectorize complex 2D RoPE kernel (1 CTA/token)](https://github.com/sgl-project/sglang/pull/60332) | 0.67 | — | 2 |  |
| 86 | SGLang | 新 PR | [[Perf] [NVIDIA] QSA: Share K across verification queries on SM90](https://github.com/sgl-project/sglang/pull/60471) | 0.67 | — | 2 |  |
| 87 | SGLang | 新 PR | [[Perf] speculative: Skip Mamba track commit when no request crosses a track interval](https://github.com/sgl-project/sglang/pull/60475) | 0.67 | — | 2 |  |
| 88 | SGLang | 新 PR | [[Feat] hicache: Add external host allocator hooks for a storage-owned host pool](https://github.com/sgl-project/sglang/pull/60505) | 0.67 | — | 2 |  |
| 89 | SGLang | 新 PR | [[Feat] [Intel] models: Support FP32 lm_head execution and CPU backend overrides for Flint and HunYuan-v3](https://github.com/sgl-project/sglang/pull/60522) | 0.67 | — | 2 |  |
| 90 | SGLang | 新 PR | [[Feat] [XPU] MoE: Run compressed-tensors W4A16 MoE via sgl-kernel grouped GEMM](https://github.com/sgl-project/sglang/pull/60539) | 0.67 | — | 2 |  |
| 91 | Megatron-LM | 新 PR | [Run the MTP heads' output projection in NVFP4 (mtp_output_layer_fp4)](https://github.com/NVIDIA/Megatron-LM/pull/10923) | 0.67 | — | 17 |  |
| 92 | verl | 新 PR | [[perf, hardware, training_utils] feat: add Gluon fused linear cross entropy backend for AMD gfx950 (MI350X / MI355X)](https://github.com/verl-project/verl/pull/9427) | 0.67 | — | 3 |  |
| 93 | Megatron-LM | 新 PR | [Support non-power-of-two stream counts in Triton mHC kernels](https://github.com/NVIDIA/Megatron-LM/pull/10964) | 0.67 | — | 2 |  |
| 94 | PyTorch | 新 PR | [[c10d] Add _new_reconfigurable_group for a group across separate launches](https://github.com/pytorch/pytorch/pull/210710) | 0.67 | — | 2 |  |
| 95 | PyTorch | 新 PR | [[Quantization][GPT-fast] Add NormSub calibration for low-bit weight-only transformers](https://github.com/pytorch/pytorch/pull/210736) | 0.67 | — | 2 |  |
| 96 | SGLang | 新 PR | [[Feat] [Intel] GLM-5.3-Flash: [6/N] Support arbitrary num_experts and optimize CPU MoE top-k kernels](https://github.com/sgl-project/sglang/pull/60438) | 0.66 | — | 1 |  |
| 97 | SGLang | 新 PR | [[Feat] multimodal: Add GLM-5.3 image strategy to token-space processor](https://github.com/sgl-project/sglang/pull/60525) | 0.66 | — | 1 |  |
| 98 | PyTorch | 新 PR | [[MPS] Add Metal function constants](https://github.com/pytorch/pytorch/pull/210645) | 0.66 | — | 1 |  |
| 99 | PyTorch | 新 PR | [Enable native NCCL EP routing updates and validation](https://github.com/pytorch/pytorch/pull/210745) | 0.66 | — | 1 |  |
| 100 | Megatron-LM | 新 PR | [perf(gtp): add configurable wgrad reduce-scatter lag with event-guarded buffer reuse](https://github.com/NVIDIA/Megatron-LM/pull/10959) | 0.66 | — | 11 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 8334 tokens · 输出 2558 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-23`；强制重算：加 `--force`。
