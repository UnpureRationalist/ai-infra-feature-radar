# 2026-12-18 · Infra Feature Radar

> 追踪窗口：2026-12-17 00:00 – 2026-12-18 00:00（Asia/Shanghai）
> 扫描 PR 1033 条 / Release 6 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 205 条追踪候选 · 已落地/发布 54 条 · 新提案 151 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 1 · PR 2

### 新 Release

- **v0.3.0-rc.4** — v0.3.0-rc.4 主要改进 Bash 工具的参数兼容性，执行命令时可省略 description 参数直接运行。

### 值得看的 PR

- **0.70** [[HybridEP] Support packed MN-major MXFP8 scales in low-latency dispatch](https://github.com/deepseek-ai/DeepEP/pull/867) — DeepEP · 在低延迟 dispatch 中支持 packed MN-major MXFP8 scale 输出，按 32-bit 批量拷贝相邻 UE8M0 字节，并为 Buffer.low_latency_dispatch 增加关键字选项以选择该布局，默认仍保留六维 swizzled 输出。
- **0.61** [mhc: optimize Ascend Sinkhorn with register-resident SoA layout and adaptive tiling](https://github.com/deepseek-ai/TileKernels/pull/57) — TileKernels · 重写 Ascend 上的 mhc_sinkhorn_fwd_asc 与 mhc_sinkhorn_bwd_asc，改用寄存器驻留的 token-parallel SoA 布局、共享编译期宏抽象和基于 UB 预算的自适应 token_block_size 选择，并移除 packed-AoS 旧分支。

## 已落地 / 新发布

### 1. [backend: Add an nvCOMP backend for lossless GPU compression](https://github.com/ai-dynamo/nixl/pull/2819)
`NIXL` · 已合入 · @w1ldptr · Kernel/编译、分布式/通信、模型/架构

**综合 0.90**（规则 0.95 / LLM 0.80）

> 为 GPU 间/显存内数据传输提供可选的压缩路径，可降低带宽与存储压力，且复用现有内存注册与请求 API，便于集成到推理/训练数据搬运链路。

**摘要**：NIXL 新增 NVCOMP 后端，基于 nvCOMP 在 GPU 显存中做无损 ANS 压缩，支持同一 CUDA 设备上的 loopback 传输：NIXL_WRITE 编码到目标缓冲区，NIXL_READ 解码到调用方输出缓冲区，并包含 CUDA 13 wheel 打包。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 分布式/通信；67 评论 / 0 reaction；改动：46 files, +6412/-25；项目优先级 0.85

[打开 GitHub](https://github.com/ai-dynamo/nixl/pull/2819) · [Files changed](https://github.com/ai-dynamo/nixl/pull/2819/files)

### 2. [[Feat] Step5: Add multi-layer MTP speculative decoding](https://github.com/sgl-project/sglang/pull/56992)
`SGLang` · 已合入 · @yhyang201 · 模型/架构、Kernel/编译、推理/服务

**综合 0.88**（规则 0.93 / LLM 0.80）

> 多步 MTP 投机解码是提升大模型 decode 吞吐的关键手段，该实现展示了多层草稿模型与 SWA 注意力后端的集成方式。

**摘要**：为 stepfun-ai/Step-5-Preview 增加三层 MTP 投机解码，以多层 EAGLE 方式运行（--speculative-num-steps 3、topk 1、draft tokens 4），新增 Step5MTP 草稿模型并让目标模型返回最终 norm 前的 hidden states。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：模型/架构 / Kernel/编译；26 评论 / 0 reaction；改动：19 files, +942/-65；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/56992) · [Files changed](https://github.com/sgl-project/sglang/pull/56992/files)

### 3. [[Feature][Kernel] Enable triton autotuning for config reliant kernels](https://github.com/vllm-project/vllm/pull/59492)
`vLLM` · 已合入 · @giuseppegrossi · Kernel/编译、模型/架构、量化

**综合 0.88**（规则 0.92 / LLM 0.80）

> 让依赖静态配置表的 Triton kernel 能按实际模型 shape 自动调优，且默认关闭、对多卡安全，是 kernel 性能调优基础设施的通用扩展。

**摘要**：新增 --enable-triton-autotune 开关，在 kernel warmup 阶段、CUDA graph 捕获之前，对从 JSON 配置表读取 launch config 的 Triton kernel 进行自动调优，首个接入的是 Mamba selective_state_update，并支持多 GPU 间确定性分工与配置同步。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 模型/架构；23 评论 / 0 reaction；改动：14 files, +1203/-19；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/59492) · [Files changed](https://github.com/vllm-project/vllm/pull/59492/files)

### 4. [[Perf][LoRA] Enable LoRA dual stream by default for small batches](https://github.com/vllm-project/vllm/pull/74600)
`vLLM` · 已合入 · @jeejeelee · 推理/服务、Kernel/编译、RL/后训练

**综合 0.86**（规则 0.86）

**摘要**：LoRA dual stream (running the LoRA shrink/expand on an auxiliary CUDA stream so it overlaps the base GEMM) was opt-in via VLLM_LORA_ENABLE_DUAL_STREAM.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / Kernel/编译；7 评论 / 0 reaction；改动：15 files, +70/-107；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/74600) · [Files changed](https://github.com/vllm-project/vllm/pull/74600/files)

### 5. [[Model] Nemotron Shortcut: support LoRA with BF16 experts (language model only)](https://github.com/vllm-project/vllm/pull/74298)
`vLLM` · 已合入 · @danisereb · 量化、Kernel/编译、模型/架构

**综合 0.86**（规则 0.86）

**摘要**：Nemotron Shortcut does not support LoRA: the model does not implement SupportsLoRA. Adding it is not enough on its own, for three reasons:
its routed experts use the model's own clamped ReLU² kernels, which do not apply…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / Kernel/编译；8 评论 / 0 reaction；改动：13 files, +221/-75；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/74298) · [Files changed](https://github.com/vllm-project/vllm/pull/74298/files)

## 新提案 / 进行中

- **0.83** [[Feature] Activation monitors: probe loader, V1 engine (PP & spec decode), Python & Rust OpenAI serving](https://github.com/vllm-project/vllm/pull/75213) — vLLM · 新 PR — 端到端新增线性 residual-stream activation monitors，覆盖 vLLM V1 离线 LLM API、Python 与 Rust OpenAI 服务，并支持 PP 与 speculative decoding，通过 --activation-monitor-config 配置。
- **0.77** [[XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch](https://github.com/vllm-project/vllm/pull/75111) — vLLM · 新 PR — 为 Intel XPU 新增 TorchInt4W4A16LinearKernel，使 --linear-backend=torch 可将 INT4 weight-only（W4A16）线性层分派到 PyTorch 原生 torch._weight_int4pack_mm_with_scales_and_zeros，且不依赖 vllm-xpu-kernels。
- **0.77** [[recipes] Add native LoRA recipes for 11 model families](https://github.com/NVIDIA/Megatron-LM/pull/10815) — Megatron-LM · 新 PR — 为 11 个模型家族新增 41 个原生 LoRA recipe，基于各模型的 SFT recipe 加上 LoRAConfig，在冻结基座 checkpoint 上训练 adapter，并保持 Bridge 的数据、并行与优化器设置。
- **0.72** [[recipes] Add DeepSeek-V4 pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10817) — Megatron-LM · 新 PR — What does this PR do?

Add native Megatron-LM pretraining recipes for DeepSeek-V4-Flash on GB200, ported from Megatron Bridge's DeepSeek-V4 GB200 recipes.…
- **0.72** [[Feat] multimodal: Support metadata-only image_sizes on PD decode](https://github.com/sgl-project/sglang/pull/58824) — SGLang · 新 PR — In prefill/decode (PD) disaggregation, decode workers never run the vision encoder; #54560 already strips pixel tensors before dispatching to the scheduler, yet decode workers still receive, deserialize, and decode full…
- **0.72** [[Feat] speculative: Support DFLASH under pipeline parallelism](https://github.com/sgl-project/sglang/pull/59043) — SGLang · 新 PR — > This PR description was written with the help of AI tools. I wrote the code, had AI review it, and then went through all of it again myself.

SGLANG_ENABLE_PP_SPEC lets EAGLE decode under pipeline parallelism on a non-…
- **0.72** [[PyTorch] Add NVFP4 UE5M3 single-level weight/activation zoo factory](https://github.com/NVIDIA/TransformerEngine/pull/4134) — TransformerEngine · 新 PR — Adds nvfp4_ue5m3_tensor_scaled_grad_factory to the CustomRecipe quantizer factory zoo.
It is a base NVFP4 recipe with UE5M3 block scales, single-level scaling for weights and activations, and two-level scaling for gradie…
- **0.71** [[MoE] Add opt-in checkpoint-scoped router replay for activation recomputation](https://github.com/NVIDIA/Megatron-LM/pull/10799) — Megatron-LM · 新 PR — What does this PR do?

Add an explicit opt-in configuration (moe_router_replay_on_recompute: bool = False) and invocation-scoped CheckpointRouterReplayScope / checkpoint_with_router_replay helper so MoE layers record com…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | NIXL | 已合入 | [backend: Add an nvCOMP backend for lossless GPU compression](https://github.com/ai-dynamo/nixl/pull/2819) | 0.90 | 0.80 | 67 | 46 files, +6412/-25 |
| 2 | SGLang | 已合入 | [[Feat] Step5: Add multi-layer MTP speculative decoding](https://github.com/sgl-project/sglang/pull/56992) | 0.88 | 0.80 | 26 | 19 files, +942/-65 |
| 3 | vLLM | 已合入 | [[Feature][Kernel] Enable triton autotuning for config reliant kernels](https://github.com/vllm-project/vllm/pull/59492) | 0.88 | 0.80 | 23 | 14 files, +1203/-19 |
| 4 | vLLM | 已合入 | [[Perf][LoRA] Enable LoRA dual stream by default for small batches](https://github.com/vllm-project/vllm/pull/74600) | 0.86 | — | 7 | 15 files, +70/-107 |
| 5 | vLLM | 已合入 | [[Model] Nemotron Shortcut: support LoRA with BF16 experts (language model only)](https://github.com/vllm-project/vllm/pull/74298) | 0.86 | — | 8 | 13 files, +221/-75 |
| 6 | SGLang | 已合入 | [[Perf] [NVIDIA] mhc: Add SM103a TMA HC-mix and Sinkhorn decode kernel](https://github.com/sgl-project/sglang/pull/56577) | 0.85 | — | 7 | 8 files, +700/-2 |
| 7 | SGLang | 已合入 | [[Perf] openai: Cache ebnf and full_assistant_ebnf tool-call constraints](https://github.com/sgl-project/sglang/pull/58976) | 0.85 | — | 15 | 4 files, +136/-35 |
| 8 | vLLM | 已合入 | [[Perf][Attention] Optimize Triton unified attention for head_dim=512 and sliding-window decode](https://github.com/vllm-project/vllm/pull/60317) | 0.85 | 0.80 | 26 | 2 files, +368/-19 |
| 9 | vLLM | 已合入 | [[Perf] Hierarchical shared-memory + Gloo P2P CPU all-reduce with futex waits](https://github.com/vllm-project/vllm/pull/74376) | 0.84 | — | 10 | 3 files, +383/-14 |
| 10 | vLLM | 已合入 | [[Perf][Model] Start experts after the mixer and batch prefill attention calls](https://github.com/vllm-project/vllm/pull/74666) | 0.84 | — | 6 | 10 files, +384/-61 |
| 11 | SGLang | 已合入 | [[Perf] [NPU] attention: Capture DeepSeek V4.1 DSpark verify metadata in NPUGraph](https://github.com/sgl-project/sglang/pull/54913) | 0.83 | — | 17 | 2 files, +107/-7 |
| 12 | vLLM | 已合入 | [[Perf][KV Offload] Index evictable chunks in CPU ARC policy to eliminate O(N) eviction scans](https://github.com/vllm-project/vllm/pull/73611) | 0.83 | — | 8 | 3 files, +505/-36 |
| 13 | SGLang | 已合入 | [[Perf] openai: Cache the serialized tool-call constraint across requests](https://github.com/sgl-project/sglang/pull/47018) | 0.83 | — | 5 | 6 files, +348/-30 |
| 14 | vLLM | 新 PR | [[Feature] Activation monitors: probe loader, V1 engine (PP & spec decode), Python & Rust OpenAI serving](https://github.com/vllm-project/vllm/pull/75213) | 0.83 | 1.00 | 9 |  |
| 15 | Megatron-LM | 已合入 | [Add an option to dispatch DDP param all-gathers in forward order](https://github.com/NVIDIA/Megatron-LM/pull/9521) | 0.83 | — | 6 | 8 files, +327/-9 |
| 16 | SGLang | 已合入 | [[Perf] disaggregation: Read the Mooncake room-queue-sharding switch at startup](https://github.com/sgl-project/sglang/pull/58877) | 0.81 | — | 8 | 4 files, +33/-4 |
| 17 | vLLM | 已合入 | [[Perf][ROCm] Skip KV tiles before the sliding window in paged decode](https://github.com/vllm-project/vllm/pull/71151) | 0.81 | — | 9 | 2 files, +94/-1 |
| 18 | SGLang | 已合入 | [[Feat] grpc: Report the api.v1 proto version in GetServerInfo](https://github.com/sgl-project/sglang/pull/56837) | 0.80 | — | 6 | 7 files, +32/-2 |
| 19 | SGLang | 已合入 | [[Feat] Live_update: Live update interface](https://github.com/sgl-project/sglang/pull/56515) | 0.80 | 0.60 | 16 | 13 files, +1491/-0 |
| 20 | SGLang | 已合入 | [[Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | 0.80 | 0.60 | 34 | 6 files, +1386/-266 |
| 21 | SGLang | 已合入 | [[Perf] pd/pp: Copy prefill results to the host on the copy stream](https://github.com/sgl-project/sglang/pull/56624) | 0.80 | — | 6 | 4 files, +67/-7 |
| 22 | vLLM | 已合入 | [[XPU][Kernel] Enable RowWiseTorchFp8LinearKernel on XPU](https://github.com/vllm-project/vllm/pull/74202) | 0.80 | — | 7 | 3 files, +50/-5 |
| 23 | vLLM | 已合入 | [[Perf][Core][KV Connector] Sort allocated KV blocks in ascending order when KV connector is enabled](https://github.com/vllm-project/vllm/pull/74129) | 0.79 | — | 9 | 2 files, +19/-2 |
| 24 | SGLang | 已合入 | [[Perf] glm47: Reduce full-assistant grammar overhead via batched masks, thinking fast path, and shared metadata](https://github.com/sgl-project/sglang/pull/40970) | 0.78 | 0.60 | 12 | 10 files, +811/-3 |
| 25 | Megatron-LM | 已合入 | [feat(bridge): add xiaomi-mimo V2.6 Flash RL text model support](https://github.com/NVIDIA/Megatron-LM/pull/10729) | 0.78 | 0.60 | 14 | 10 files, +1275/-0 |
| 26 | vLLM | 已合入 | [[Perf][Rust Frontend] Decode byte-level tokens incrementally from their raw bytes](https://github.com/vllm-project/vllm/pull/74580) | 0.78 | 0.60 | 8 | 9 files, +1390/-901 |
| 27 | vLLM | 已合入 | [[Perf][MoE] Tune FP8 W8A8 Mixtral TP1 on RTX PRO 5000 72GB Blackwell](https://github.com/vllm-project/vllm/pull/74040) | 0.78 | — | 5 | 1 files, +195/-0 |
| 28 | SGLang | 已合入 | [[Perf] disaggregation: Add opt-in flag for non-blocking PD decode prealloc and admit](https://github.com/sgl-project/sglang/pull/56023) | 0.78 | — | 7 | 2 files, +21/-9 |
| 29 | SGLang | 已合入 | [[Perf] fla: Reuse u in-place for v_new and free intermediates early in GDN/KDA chunk forward](https://github.com/sgl-project/sglang/pull/56758) | 0.78 | 0.60 | 29 | 4 files, +203/-2 |
| 30 | SGLang | 已合入 | [[Perf] multimodal/glm4v: Skip redundant tokenization and unused mRoPE](https://github.com/sgl-project/sglang/pull/55855) | 0.77 | 0.60 | 17 | 5 files, +452/-14 |
| 31 | vLLM | 已合入 | [[Core] Send new requests' block IDs to workers as int32 arrays](https://github.com/vllm-project/vllm/pull/75084) | 0.77 | 0.60 | 3 | 15 files, +119/-45 |
| 32 | SGLang | 已合入 | [[Perf] dspark: Write verify ids in place and fuse spec relay gather](https://github.com/sgl-project/sglang/pull/50049) | 0.77 | — | 4 |  |
| 33 | SGLang | 已合入 | [[Perf] [NVIDIA] muse-spark: Share one MegaMoE symmetric buffer across expert precisions](https://github.com/sgl-project/sglang/pull/58264) | 0.77 | — | 5 |  |
| 34 | verl | 已合入 | [[tpu] feat: add Qwen3.5-35B-A3B 4K GSM8K TorchTitan GRPO script](https://github.com/verl-project/verl/pull/9105) | 0.77 | — | 7 |  |
| 35 | vLLM | 新 PR | [[XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch](https://github.com/vllm-project/vllm/pull/75111) | 0.77 | 0.80 | 16 |  |
| 36 | Megatron-LM | 新 PR | [[recipes] Add native LoRA recipes for 11 model families](https://github.com/NVIDIA/Megatron-LM/pull/10815) | 0.77 | 0.80 | 19 |  |
| 37 | SGLang | 已合入 | [[Feat] diffusion: Add the auto-residency ServerArgs overlay and a shared HostPin ledger](https://github.com/sgl-project/sglang/pull/58172) | 0.76 | — | 3 |  |
| 38 | vLLM | 已合入 | [[Recipe] Kimi-K3.1-Pro: add B300 AgentX 1P5D points and aggregated Mooncake preset](https://github.com/vllm-project/vllm/pull/75060) | 0.76 | — | 3 |  |
| 39 | SGLang | 已合入 | [[Perf] [AMD] muse-spark: Fold the unpooler split-K sum into the residual boundary](https://github.com/sgl-project/sglang/pull/55137) | 0.75 | — | 2 |  |
| 40 | SGLang | 已合入 | [[Perf] [AMD] muse-spark: Project the DFlash context before the sequence-parallel gather](https://github.com/sgl-project/sglang/pull/55140) | 0.75 | — | 2 |  |
| 41 | SGLang | 已合入 | [[Feat] weight-checker: [sglang-miles] Add a kernel_state_checksum action covering tensors held as module attributes](https://github.com/sgl-project/sglang/pull/56464) | 0.75 | — | 2 |  |
| 42 | SGLang | 已合入 | [[Feat] diffusion: Add layerwise offload size accessors, pin tiers and runtime layout API](https://github.com/sgl-project/sglang/pull/58169) | 0.75 | — | 2 |  |
| 43 | LMCache | Release | [Release v0.6.0rc2 · Rebellions RBLN](https://github.com/LMCache/LMCache/releases/tag/v0.6.0rc2-rbln) | 0.73 | — | 0 |  |
| 44 | LMCache | Release | [Release v0.6.0rc2 · ROCm (gfx942, gfx950)](https://github.com/LMCache/LMCache/releases/tag/v0.6.0rc2-rocm) | 0.73 | — | 0 |  |
| 45 | LMCache | Release | [Release v0.6.0rc2 · AMD ROCm 7.2.4 / torch 2.10.0 git3d3aa833 / cp312 / CXX11 ABI=1](https://github.com/LMCache/LMCache/releases/tag/v0.6.0rc2-rocm-torch210) | 0.73 | — | 0 |  |
| 46 | LMCache | Release | [Release v0.6.0rc2 · Intel XPU (SYCL)](https://github.com/LMCache/LMCache/releases/tag/v0.6.0rc2-xpu) | 0.73 | — | 0 |  |
| 47 | SGLang | 已合入 | [[Perf] [AMD] muse-spark: Run the prefill FP8 GEMMs at the recipe's widths on hipBLASLt](https://github.com/sgl-project/sglang/pull/56306) | 0.73 | — | 1 |  |
| 48 | SGLang | 已合入 | [[Feat] disaggregation: Allow the fake backend for prefill benchmarks](https://github.com/sgl-project/sglang/pull/58015) | 0.73 | — | 1 |  |
| 49 | SGLang | 已合入 | [[Feat] model-runner: Add a pluggable graph-pool borrow backend and dummy-run buffer opt-outs](https://github.com/sgl-project/sglang/pull/58515) | 0.73 | — | 1 |  |
| 50 | vLLM | 已合入 | [[ROCm][Perf][DSv4.1] Fold the consumer remap into top-512](https://github.com/vllm-project/vllm/pull/67366) | 0.73 | — | 11 |  |
| 51 | SGLang | 已合入 | [[Feat] fa4: Add a frozen copy of the vendored FA4 CuTe directory and wrapper](https://github.com/sgl-project/sglang/pull/58526) | 0.72 | — | 1 |  |
| 52 | Megatron-LM | 新 PR | [[recipes] Add DeepSeek-V4 pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10817) | 0.72 | — | 10 |  |
| 53 | SGLang | 新 PR | [[Feat] multimodal: Support metadata-only image_sizes on PD decode](https://github.com/sgl-project/sglang/pull/58824) | 0.72 | — | 7 |  |
| 54 | vLLM | 已合入 | [[Recipe][ROCm] Qwen4-35B-A3B: prefill CUDA graphs and probabilistic MTP drafts for agentic traffic on MI355X](https://github.com/vllm-project/vllm/pull/73077) | 0.72 | — | 9 |  |
| 55 | SGLang | 新 PR | [[Feat] speculative: Support DFLASH under pipeline parallelism](https://github.com/sgl-project/sglang/pull/59043) | 0.72 | — | 8 |  |
| 56 | TransformerEngine | 新 PR | [[PyTorch] Add NVFP4 UE5M3 single-level weight/activation zoo factory](https://github.com/NVIDIA/TransformerEngine/pull/4134) | 0.72 | — | 3 |  |
| 57 | Megatron-LM | 新 PR | [[MoE] Add opt-in checkpoint-scoped router replay for activation recomputation](https://github.com/NVIDIA/Megatron-LM/pull/10799) | 0.71 | — | 8 |  |
| 58 | vLLM | 新 PR | [[Feature][Model Loader] Allow stopping and joining checkpoint prefetch](https://github.com/vllm-project/vllm/pull/75001) | 0.71 | — | 2 |  |
| 59 | vLLM | 新 PR | [[XPU] Enable DeepSeek-V4 modeling with DeepKLOX and Token-Parallel Attention](https://github.com/vllm-project/vllm/pull/75210) | 0.71 | — | 6 |  |
| 60 | SGLang | 新 PR | [[Feat] sglang-processor: Support Kimi K3 / K3.1 image rendering and exact visual token computation](https://github.com/sgl-project/sglang/pull/59123) | 0.71 | — | 5 |  |
| 61 | SGLang | 新 PR | [[Perf] mamba: Reuse causal conv1d prefill kernels across token counts](https://github.com/sgl-project/sglang/pull/58806) | 0.71 | — | 2 |  |
| 62 | TransformerEngine | 新 PR | [[PyTorch][Common] Support clamped SwiGLU and SiTU in BF16 and MXFP8 EP overlap](https://github.com/NVIDIA/TransformerEngine/pull/4127) | 0.70 | — | 2 |  |
| 63 | vLLM | 新 PR | [[Feature][Spec Decode] Add short-form launch support for LiLiCorr Speculators config-format](https://github.com/vllm-project/vllm/pull/75008) | 0.70 | — | 5 |  |
| 64 | SGLang | 新 PR | [[Perf] scheduler: Reuse prompt IDs for shortest-prefill-first ranking](https://github.com/sgl-project/sglang/pull/58924) | 0.70 | 0.60 | 8 |  |
| 65 | SGLang | 新 PR | [[Feat] rust-server: Async multimodal offload, ingress context and status-carrying media/abort errors](https://github.com/sgl-project/sglang/pull/58880) | 0.70 | — | 4 |  |
| 66 | SGLang | 新 PR | [[Feat] rust-server: Process a request's multimodal input without a /generate](https://github.com/sgl-project/sglang/pull/58887) | 0.70 | — | 4 |  |
| 67 | SGLang | 新 PR | [[Feat] unified_cache: Support Full+SWA MHA pools and post-capture VMM backing in MooncakeDirectLinker](https://github.com/sgl-project/sglang/pull/58933) | 0.70 | — | 4 |  |
| 68 | SGLang | 新 PR | [[Feat] disaggregation: Report prefill bootstrap requests that decode has reserved KV for](https://github.com/sgl-project/sglang/pull/58949) | 0.70 | — | 4 |  |
| 69 | SGLang | 新 PR | [[Perf] disagg: generalize non-blocking decode metadata readback and offload ZMQ send_metadata](https://github.com/sgl-project/sglang/pull/58968) | 0.70 | — | 4 |  |
| 70 | DeepSeek | 新 PR | [[HybridEP] Support packed MN-major MXFP8 scales in low-latency dispatch](https://github.com/deepseek-ai/DeepEP/pull/867) | 0.70 | 0.80 | 1 |  |
| 71 | SGLang | 已合入 | [[Perf] [AMD] muse-spark: Fuse the Ulysses norm-gate with its FP8 row quant](https://github.com/sgl-project/sglang/pull/55138) | 0.70 | — | 0 |  |
| 72 | SGLang | 新 PR | [[Perf] dllm: Partition Gemma4Renoise denoising across TP ranks](https://github.com/sgl-project/sglang/pull/58942) | 0.70 | — | 5 |  |
| 73 | PyTorch | 新 PR | [[XPU] [2/N] Enable F.quantize_tensor_dual on Intel GPU](https://github.com/pytorch/pytorch/pull/210006) | 0.70 | — | 5 |  |
| 74 | PyTorch | 新 PR | [[Inductor][NVGEMM] Add missing fence_view_async_tmem_load before acc_pipeline.consumer_release](https://github.com/pytorch/pytorch/pull/210020) | 0.70 | — | 5 |  |
| 75 | PyTorch | 新 PR | [[dynamo] Support removing a hook registered on an intermediate tensor](https://github.com/pytorch/pytorch/pull/210025) | 0.70 | — | 5 |  |
| 76 | vLLM | 新 PR | [[Perf][MM] Parallelize online multimodal preprocessing with thread-safe SHM sender cache](https://github.com/vllm-project/vllm/pull/75195) | 0.69 | — | 4 |  |
| 77 | vLLM | 新 PR | [[RL][AuxOutput] Add vocab-parallel top-k logprobs object delivery (return_topk_logprobs)](https://github.com/vllm-project/vllm/pull/75289) | 0.69 | — | 4 |  |
| 78 | SGLang | 新 PR | [[Perf] [AMD] inkling2: Balance long-KV verify attention on gfx950](https://github.com/sgl-project/sglang/pull/58953) | 0.69 | — | 4 |  |
| 79 | verl | 新 PR | [[fsdp, model] feat: train large embeddings in row chunks with FSDP2](https://github.com/verl-project/verl/pull/9330) | 0.69 | — | 6 |  |
| 80 | vLLM | 已合入 | [[ROCm][Perf][DSv4.1] Mono: merge K2(l) + K1(l+1) at TP2](https://github.com/vllm-project/vllm/pull/73132) | 0.69 | — | 4 |  |
| 81 | SGLang | 新 PR | [[Feat] diffusion/flux3: Keep PrimsTS autotune results in FlashInfer's managed store](https://github.com/sgl-project/sglang/pull/58856) | 0.69 | 0.60 | 10 |  |
| 82 | PyTorch | 新 PR | [[refs] Allow mixed dtypes in refs.equal to match eager](https://github.com/pytorch/pytorch/pull/209937) | 0.69 | — | 4 |  |
| 83 | PyTorch | 新 PR | [[utils] Support args and state together in show_pickle formatting](https://github.com/pytorch/pytorch/pull/209941) | 0.69 | — | 4 |  |
| 84 | vLLM | 新 PR | [[XPU][Quantization] Support QuantizedActivation in XPUMxFp8LinearKernel](https://github.com/vllm-project/vllm/pull/75209) | 0.69 | 0.60 | 11 |  |
| 85 | Mooncake | 已合入 | [[P2PStore] Add opt-in parallel prefaulting for large regular-page shared memory](https://github.com/kvcache-ai/Mooncake/pull/6555) | 0.69 | — | 0 |  |
| 86 | vLLM | 新 PR | [[Feature][Spec Decode][LoRA] Add LoRA hooks for draft-model speculators](https://github.com/vllm-project/vllm/pull/75095) | 0.69 | — | 3 |  |
| 87 | vLLM | 新 PR | [[Feature][CUDA graph] Calibrate the piecewise CUDA graph replay threshold at startup](https://github.com/vllm-project/vllm/pull/75279) | 0.69 | — | 3 |  |
| 88 | SGLang | 新 PR | [[Feat] cuda-graph: Decline persistence SAVE when FlashInfer autotune cache reuse is off](https://github.com/sgl-project/sglang/pull/59126) | 0.69 | 0.60 | 9 |  |
| 89 | SGLang | 新 PR | [[Perf] [AMD] inkling2: Tune the gfx950 target-verify attention and prologue launches](https://github.com/sgl-project/sglang/pull/58804) | 0.68 | — | 3 |  |
| 90 | SGLang | 新 PR | [[Feat] benchmark: Support skewed input lengths in model_batch](https://github.com/sgl-project/sglang/pull/59014) | 0.68 | — | 3 |  |
| 91 | vLLM | 新 PR | [[Perf][PCP][Spec Decode] Project DFlash auxiliary hidden states before PCP all-gather](https://github.com/vllm-project/vllm/pull/75186) | 0.68 | — | 2 |  |
| 92 | PyTorch | 新 PR | [[optim] Add capturable flag to SGD](https://github.com/pytorch/pytorch/pull/210017) | 0.68 | — | 3 |  |
| 93 | PyTorch | 新 PR | [Add recompile hint for CONSTANT_MATCH on None optimizer grads](https://github.com/pytorch/pytorch/pull/209965) | 0.67 | — | 2 |  |
| 94 | PyTorch | 新 PR | [[_native] Allow CuTeDSL 4.9.0](https://github.com/pytorch/pytorch/pull/210044) | 0.67 | — | 2 |  |
| 95 | vLLM | 新 PR | [[Perf][Core] Skip ineligible request block hashing](https://github.com/vllm-project/vllm/pull/75100) | 0.67 | — | 2 |  |
| 96 | vLLM | 新 PR | [[Perf][Scheduler] Fast-skip redundant head-of-line prefix/connector lookups](https://github.com/vllm-project/vllm/pull/75158) | 0.67 | — | 2 |  |
| 97 | vLLM | 新 PR | [[Perf][Warmup] DeepSeek-V4.1-Flash: warm up FP32 Gumbel kernel](https://github.com/vllm-project/vllm/pull/75229) | 0.67 | — | 2 |  |
| 98 | vLLM | 新 PR | [[Perf][KV Connector] Pin HF3FS shared memory for CUDA transfers](https://github.com/vllm-project/vllm/pull/75236) | 0.67 | — | 2 |  |
| 99 | vLLM | 新 PR | [[XPU] Enable the NIXL EPLB communicator for mooncake_ep on Intel XPU](https://github.com/vllm-project/vllm/pull/75295) | 0.67 | — | 2 |  |
| 100 | SGLang | 新 PR | [[Perf] [NVIDIA] moe: Tune H20 BF16 Triton MoE for Qwen4-35B-A3B at TP8](https://github.com/sgl-project/sglang/pull/58945) | 0.67 | — | 2 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 8041 tokens · 输出 2726 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-18`；强制重算：加 `--force`。
