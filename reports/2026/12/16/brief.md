# 2026-12-16 · Infra Feature Radar

> 追踪窗口：2026-12-15 00:00 – 2026-12-16 00:00（Asia/Shanghai）
> 扫描 PR 1014 条 / Release 0 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 219 条追踪候选 · 已落地/发布 40 条 · 新提案 179 条

## 已落地 / 新发布

### 1. [[Common][PyTorch] Add FusedMoE with EP dispatch/combine and GEMM overlap](https://github.com/NVIDIA/TransformerEngine/pull/3906)
`TransformerEngine` · 已合入 · @phu0ngng · Kernel/编译、RL/后训练、分布式/通信

**综合 0.97**（规则 0.95 / LLM 1.00）

> MoE 训练/推理中 EP 通信与 GEMM 的重叠是核心瓶颈，该实现直接决定大规模 MoE 的吞吐与显存效率。

**摘要**：新增 FusedMoE 融合算子，将 MoeDispatch、GroupedLinear、ScaledSwiGLU、GroupedLinear 与 MoeCombine 融合，并让 NCCL EP dispatch 与 FC1、combine 与 FC2 在前向和反向中重叠；支持 Blackwell/Rubin 上的 BF16 与 MXFP8（E4M3），并提供固定容量 CUDA graph 与 eager receive sizing。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / RL/后训练；7 评论 / 1 reaction；改动：61 files, +7841/-568；项目优先级 0.90

[打开 GitHub](https://github.com/NVIDIA/TransformerEngine/pull/3906) · [Files changed](https://github.com/NVIDIA/TransformerEngine/pull/3906/files)

### 2. [[Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271)
`SGLang` · 已合入 · @qybnb · Kernel/编译、推理/服务、模型/架构

**综合 0.88**（规则 0.92 / LLM 0.80）

> DCP 场景下 KV 分片与 P/D 传输策略影响 NPU 上长上下文推理的通信开销与正确性。

**摘要**：在 NPU 上将 MLA 与 DSA 目标 attention KV 从 page ownership 切换为 token ownership（token 交错分片），并支持经 Mooncake 与 Ascend 的 P/D 传输，传输前用 Triton kernel 将各 decode rank 的 KV gather 到连续 NPU buffer。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 推理/服务；18 评论 / 0 reaction；改动：30 files, +938/-499；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/49271) · [Files changed](https://github.com/sgl-project/sglang/pull/49271/files)

### 3. [[Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952)
`SGLang` · 已合入 · @hzh0425 · 推理/服务、KV Cache/显存、分布式/通信

**综合 0.86**（规则 0.90 / LLM 0.80）

> 共享 L3 KV 存储下，路由策略从 prefix-sticky 转向负载均衡可缓解多轮偏斜负载的 GPU 不均衡。

**摘要**：在 sgl-router 中新增基于全池 L3 telemetry 的自适应 TTFT-aware load_based 调度策略，综合计算队列、L3 prefetch 等待与 decode 压力进行路由，且对现有策略无运行时开销。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / KV Cache/显存；7 评论 / 0 reaction；改动：30 files, +1507/-29；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/56952) · [Files changed](https://github.com/sgl-project/sglang/pull/56952/files)

### 4. [[Feat] spec: DMTP (native MTP T1 + dual-anchor DFlash2) for Qwen4](https://github.com/sgl-project/sglang/pull/55468)
`SGLang` · 已合入 · @Qiaolin-Yu · 推理/服务、模型/架构、Kernel/编译

**综合 0.86**（规则 0.89 / LLM 0.80）

> 投机解码方案直接影响 Qwen4 类模型的 decode 吞吐，且涉及新模型架构的适配。

**摘要**：为 Qwen4 新增 DMTP 投机解码：目标模型原生 MTP 层生成首个 draft token T1，再由 dual-anchor DFlash2 draft 生成后续 block，并加入 HC DFlash draft 层与 DMTPT1Residual。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / 模型/架构；12 评论 / 0 reaction；改动：13 files, +916/-32；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/55468) · [Files changed](https://github.com/sgl-project/sglang/pull/55468/files)

### 5. [[Feat] super_node_sharing: add SupernodeLinker peer L1/L3 KV sharing backend (5/N)](https://github.com/sgl-project/sglang/pull/56963)
`SGLang` · 已合入 · @hzh0425 · KV Cache/显存、推理/服务

**综合 0.85**（规则 0.88 / LLM 0.80）

> 为跨节点 KV cache 共享与分层回退提供引擎级能力，影响长上下文与多实例部署的缓存命中率。

**摘要**：新增内置 SupernodeLinker 后端，实现 peer-to-peer L1 KV 共享并支持 L3 fallback 拼接，是 Supernode L1 KV 共享系列的引擎侧收尾部分。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：KV Cache/显存 / 推理/服务；6 评论 / 0 reaction；改动：14 files, +2353/-18；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/56963) · [Files changed](https://github.com/sgl-project/sglang/pull/56963/files)

## 新提案 / 进行中

- **0.77** [[Feat] [AMD] ergo: Enable ergo mxfp4 checkpoint with tep on gfx950](https://github.com/sgl-project/sglang/pull/58301) — SGLang · 新 PR — 在 gfx950 上启用 ergo 的 mxfp4 checkpoint 与 tep，接入 aiter 的 a16w4 ReLU² MoE 阶段和 all-reduce ep，并新增 ergo_relu2_routes 内核、非门控专家 preshuffle 及全局专家 ID 到本地槽位的转换。
- **0.77** [[Feat] nemotron_shortcut: Offload SDSA index keys through HiCache](https://github.com/sgl-project/sglang/pull/58106) — SGLang · 新 PR — 为 nemotron_shortcut 的 SDSA 模型启用 HiCache：将每 KV slot 的 BF16 index key 声明为 INDEXER sidecar 并纳入 host tier，新增 SdsaIndexerPoolHost，并让 hicache_auto_size 计入 index sidecar 的 host 预算。
- **0.77** [[Perf] spec: Share draft embed_tokens and lm_head before KV pool sizing](https://github.com/sgl-project/sglang/pull/58325) — SGLang · 新 PR — 在 speculative decoding 启动阶段，让 EAGLE/EAGLE3/NEXTN/MTP 等 draft 模型在 KV pool 容量评估前就共享目标模型的 embed_tokens 和 lm_head，避免重复加载副本。
- **0.74** [[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299) — SGLang · 新 PR — In PD disaggregation with Mooncake, when the prefill attention TP size is smaller than the decode one (for example prefill TP 4 -> decode TP 8), a non-MLA model with sliding-window attention and DFlash speculative decodi…
- **0.74** [[Perf] Hierarchical shared-memory + Gloo P2P CPU all-reduce with futex waits](https://github.com/vllm-project/vllm/pull/74376) — vLLM · 新 PR — The DP metadata sync (dp_utils.py, engine-core sync_dp_state) runs a small CPU all-reduce every step. #61767 replaced dist.all_reduce with Gloo P2P recursive doubling.…
- **0.73** [[Rust Frontend] Add pooling support to engine core client and LLM](https://github.com/vllm-project/vllm/pull/74549) — vLLM · 新 PR — The Rust frontend has no pooling path: vllm-engine-core-client cannot carry pooling_params or decode pooling_output, and Llm cannot submit a pooling request. This PR adds those lower layers.…
- **0.73** [[Feat] [NVIDIA] muse-spark: Expert relocation and a BF16 TRT-LLM expert window for out-of-tree kernels](https://github.com/sgl-project/sglang/pull/58270) — SGLang · 新 PR — The NVIDIA megakernel plugin (sgl-nvidia-mega, --enable-nvidia-megakernel) serves Muse Spark TP8 = EP8 decode steps with kernels that keep two blocks of routed experts per rank: the rank's own 32 experts and its predeces…
- **0.73** [[Perf] encoder: Avoid copying contiguous feature slices in _build_model_mm_items](https://github.com/sgl-project/sglang/pull/58387) — SGLang · 新 PR — In MMEncoder._build_model_mm_items, every non-padding batch builds per-item slices from mm_feature and concatenates them with torch.cat(feature_slices, dim=0).…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | TransformerEngine | 已合入 | [[Common][PyTorch] Add FusedMoE with EP dispatch/combine and GEMM overlap](https://github.com/NVIDIA/TransformerEngine/pull/3906) | 0.97 | 1.00 | 7 | 61 files, +7841/-568 |
| 2 | SGLang | 已合入 | [[Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271) | 0.88 | 0.80 | 18 | 30 files, +938/-499 |
| 3 | SGLang | 已合入 | [[Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | 0.86 | 0.80 | 7 | 30 files, +1507/-29 |
| 4 | SGLang | 已合入 | [[Feat] spec: DMTP (native MTP T1 + dual-anchor DFlash2) for Qwen4](https://github.com/sgl-project/sglang/pull/55468) | 0.86 | 0.80 | 12 | 13 files, +916/-32 |
| 5 | SGLang | 已合入 | [[Feat] super_node_sharing: add SupernodeLinker peer L1/L3 KV sharing backend (5/N)](https://github.com/sgl-project/sglang/pull/56963) | 0.85 | 0.80 | 6 | 14 files, +2353/-18 |
| 6 | SGLang | 已合入 | [[Perf] tokenizer_manager: Strip unused multimodal pixel tensors on PD decode dispatch](https://github.com/sgl-project/sglang/pull/54560) | 0.85 | — | 11 | 5 files, +468/-8 |
| 7 | vLLM | 已合入 | [[Spec Decode] Support standalone Cohere DSpark drafts](https://github.com/vllm-project/vllm/pull/73757) | 0.85 | — | 8 | 7 files, +464/-0 |
| 8 | vLLM | 已合入 | [[ROCm] Enable safe AITER MoE dispatch for Qwen3.6 on gfx12](https://github.com/vllm-project/vllm/pull/52869) | 0.83 | — | 24 | 2 files, +27/-7 |
| 9 | Mooncake | 已合入 | [[PG] Add opt-in latency percentiles to pgbench](https://github.com/kvcache-ai/Mooncake/pull/6426) | 0.83 | — | 10 | 2 files, +117/-25 |
| 10 | vLLM | 已合入 | [[Perf][MoE] Avoid GPU synchronization in expert ID lookups](https://github.com/vllm-project/vllm/pull/60779) | 0.82 | — | 15 | 2 files, +69/-9 |
| 11 | vLLM | 已合入 | [[Perf] Pick the SM90 block-FP8 CUTLASS kernel by M size, not M % 4](https://github.com/vllm-project/vllm/pull/60464) | 0.82 | — | 17 | 2 files, +36/-4 |
| 12 | SGLang | 已合入 | [[Perf] [AMD] deterministic: Faster Triton MoE config above 64 tokens on gfx950](https://github.com/sgl-project/sglang/pull/46323) | 0.82 | — | 9 | 3 files, +201/-8 |
| 13 | SGLang | 已合入 | [[Perf] [AMD] minimax: Keep custom all-reduce on for the M3.1 Quark export on gfx942](https://github.com/sgl-project/sglang/pull/56400) | 0.82 | — | 4 | 3 files, +74/-1 |
| 14 | vLLM | 已合入 | [[Perf][MoE] Add tuned Triton FusedMoE configs for Gemma 4 26B-A4B (E=128)](https://github.com/vllm-project/vllm/pull/60504) | 0.81 | 0.60 | 14 | 24 files, +3344/-0 |
| 15 | SGLang | 已合入 | [[Perf] [AMD] quark: Reduce the W4A16 MoE top-k combine in one triton_kernels kernel](https://github.com/sgl-project/sglang/pull/56025) | 0.81 | — | 9 | 1 files, +10/-3 |
| 16 | SGLang | 已合入 | [[Feat] [NPU] disaggregation: Enable decode radix cache for DeepSeek-V4.1](https://github.com/sgl-project/sglang/pull/57049) | 0.80 | — | 7 | 4 files, +66/-6 |
| 17 | Mooncake | 已合入 | [[Perf][PG] Zero-copy contiguous peer slice views and avoid redundant output copies](https://github.com/kvcache-ai/Mooncake/pull/6396) | 0.80 | — | 8 | 2 files, +457/-46 |
| 18 | vLLM | 已合入 | [[Perf][Batch Invariance] Keep FlashInfer GDN prefill under batch invariance](https://github.com/vllm-project/vllm/pull/74065) | 0.80 | — | 8 | 2 files, +65/-10 |
| 19 | SGLang | 已合入 | [[Perf] [NPU] deepseek-v4.1: Use CANN MhcPost on non-arch35 NPUs](https://github.com/sgl-project/sglang/pull/53273) | 0.79 | — | 6 | 3 files, +67/-2 |
| 20 | SGLang | 已合入 | [[Perf] nemotron_h: Precompile Mamba2 prefill kernels before serving](https://github.com/sgl-project/sglang/pull/51984) | 0.79 | 0.60 | 38 | 4 files, +803/-1 |
| 21 | vLLM | 已合入 | [[KV Connector] Support LMCacheMPConnector for Step5 Preview](https://github.com/vllm-project/vllm/pull/72808) | 0.78 | — | 10 | 2 files, +4/-4 |
| 22 | SGLang | 已合入 | [[Perf] dspark: Resolve draft sampling parameters by slot in one Triton launch](https://github.com/sgl-project/sglang/pull/56517) | 0.78 | 0.60 | 22 | 5 files, +329/-1 |
| 23 | SGLang | 已合入 | [[Perf] multimodal: Reuse the fast-processor CUDA pool and release it when idle](https://github.com/sgl-project/sglang/pull/55516) | 0.78 | 0.60 | 22 | 4 files, +428/-5 |
| 24 | vLLM | 已合入 | [[CPU][Attention] Support head_size_v != head_size in CPU_ATTN for MiMo-V2](https://github.com/vllm-project/vllm/pull/73570) | 0.78 | 0.60 | 8 | 14 files, +340/-170 |
| 25 | SGLang | 已合入 | [[Perf] [NVIDIA] moe: Add H200 BF16 Triton MoE configs for Beam-1.0-501B (E=256, N=320)](https://github.com/sgl-project/sglang/pull/56934) | 0.78 | — | 6 | 2 files, +36/-0 |
| 26 | vLLM | 已合入 | [[Recipe] Add Hygon BW1100 DCU support for GLM-5.3](https://github.com/vllm-project/vllm/pull/74011) | 0.78 | — | 6 | 1 files, +70/-2 |
| 27 | SGLang | 新 PR | [[Feat] [AMD] ergo: Enable ergo mxfp4 checkpoint with tep on gfx950](https://github.com/sgl-project/sglang/pull/58301) | 0.77 | 0.80 | 7 |  |
| 28 | SGLang | 已合入 | [[Perf] [AMD] MiniMax-M3: Run the vision tower's unquantized linear with F.linear](https://github.com/sgl-project/sglang/pull/54128) | 0.77 | — | 6 | 3 files, +11/-0 |
| 29 | SGLang | 已合入 | [[Feat] kimi: Support K3.1 indexer replay and LoRA rollouts](https://github.com/sgl-project/sglang/pull/55171) | 0.77 | — | 4 |  |
| 30 | SGLang | 新 PR | [[Feat] nemotron_shortcut: Offload SDSA index keys through HiCache](https://github.com/sgl-project/sglang/pull/58106) | 0.77 | 0.80 | 20 |  |
| 31 | SGLang | 已合入 | [[Perf] dsv4: Fuse early-verify and draft-block attention metadata refresh](https://github.com/sgl-project/sglang/pull/56495) | 0.77 | 0.60 | 17 | 3 files, +276/-15 |
| 32 | vLLM | 已合入 | [[Rust Frontend] Support `tool_addition` in Anthropic Messages](https://github.com/vllm-project/vllm/pull/73833) | 0.77 | — | 4 |  |
| 33 | vLLM | 已合入 | [[Model] Add RedHat NVFP4 Qwen4 recipe](https://github.com/vllm-project/vllm/pull/74366) | 0.77 | — | 4 |  |
| 34 | vLLM | 已合入 | [[Perf][MoE] Tune BF16 Triton fused MoE for H20 at E=256, N=128](https://github.com/vllm-project/vllm/pull/74509) | 0.77 | — | 4 |  |
| 35 | SGLang | 新 PR | [[Perf] spec: Share draft embed_tokens and lm_head before KV pool sizing](https://github.com/sgl-project/sglang/pull/58325) | 0.77 | 0.80 | 16 |  |
| 36 | Mooncake | 已合入 | [[Store-RS] Add persistent object policies and hard-pin protection](https://github.com/kvcache-ai/Mooncake/pull/6446) | 0.76 | — | 4 |  |
| 37 | vLLM | 已合入 | [[Benchmark] vllm-bench: accept SSE data lines without a space after the colon](https://github.com/vllm-project/vllm/pull/67538) | 0.76 | — | 3 |  |
| 38 | vLLM | 已合入 | [[Qwen4] Allow the NVFP4 KV cache for any Qwen4Exp architecture name](https://github.com/vllm-project/vllm/pull/74467) | 0.76 | — | 3 |  |
| 39 | SGLang | 已合入 | [[Feat] [NPU] dsv4: Support prefill graph context limits](https://github.com/sgl-project/sglang/pull/51203) | 0.75 | — | 3 |  |
| 40 | vLLM | 已合入 | [[4/4][Rust Frontend] Add multimodal SHM cache hit benchmark to vllm-bench](https://github.com/vllm-project/vllm/pull/73144) | 0.75 | — | 2 |  |
| 41 | SGLang | 新 PR | [[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299) | 0.74 | — | 15 |  |
| 42 | vLLM | 新 PR | [[Perf] Hierarchical shared-memory + Gloo P2P CPU all-reduce with futex waits](https://github.com/vllm-project/vllm/pull/74376) | 0.74 | — | 10 |  |
| 43 | LMCache | 已合入 | [[Docker][Client] Add lmcache-client payload image and publish it on releases](https://github.com/LMCache/LMCache/pull/7301) | 0.74 | — | 3 |  |
| 44 | vLLM | 新 PR | [[Rust Frontend] Add pooling support to engine core client and LLM](https://github.com/vllm-project/vllm/pull/74549) | 0.73 | — | 9 |  |
| 45 | SGLang | 新 PR | [[Feat] [NVIDIA] muse-spark: Expert relocation and a BF16 TRT-LLM expert window for out-of-tree kernels](https://github.com/sgl-project/sglang/pull/58270) | 0.73 | — | 12 |  |
| 46 | SGLang | 新 PR | [[Perf] encoder: Avoid copying contiguous feature slices in _build_model_mm_items](https://github.com/sgl-project/sglang/pull/58387) | 0.73 | — | 11 |  |
| 47 | vLLM | 新 PR | [[Perf][Rust Frontend] Decode byte-level tokens incrementally from their raw bytes](https://github.com/vllm-project/vllm/pull/74580) | 0.73 | — | 8 |  |
| 48 | SGLang | 新 PR | [[Feat] model/ergo: [sglang-miles] Port Ergo LoRA (attention, shared, DeepGEMM MXFP8 routed) and online-MXFP8 in-place reload](https://github.com/sgl-project/sglang/pull/58423) | 0.73 | — | 8 |  |
| 49 | Megatron-LM | 新 PR | [[recipes] Add Inkling 2 Small native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10676) | 0.73 | — | 11 |  |
| 50 | vLLM | 新 PR | [[ROCm][Attention] Add gfx950 BLOCK_M=64 2D/3D launch tuning for multi-token Triton unified attention](https://github.com/vllm-project/vllm/pull/74484) | 0.73 | — | 9 |  |
| 51 | vLLM | 新 PR | [[Perf][LoRA] Enable LoRA dual stream by default for small batches](https://github.com/vllm-project/vllm/pull/74600) | 0.72 | — | 7 |  |
| 52 | SGLang | 新 PR | [[Perf] DFlash: compute the draft KV ring's block locs inside the draft-block prepare](https://github.com/sgl-project/sglang/pull/58248) | 0.72 | — | 9 |  |
| 53 | SGLang | 新 PR | [[Perf] diffusion: Add opt-in PyAV video encoding](https://github.com/sgl-project/sglang/pull/58466) | 0.72 | — | 9 |  |
| 54 | SGLang | 已合入 | [[Feat] multimodal: [sglang-miles] DeepSeek-V4.1 token-space strategy and serving spec](https://github.com/sgl-project/sglang/pull/53155) | 0.72 | — | 1 |  |
| 55 | Megatron-LM | 新 PR | [Allow pathlib._local PosixPath in DCP metadata unpickler](https://github.com/NVIDIA/Megatron-LM/pull/10648) | 0.72 | — | 10 |  |
| 56 | Megatron-LM | 新 PR | [[recipes] Add Beam native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10675) | 0.72 | — | 10 |  |
| 57 | SGLang | 新 PR | [[Perf] [NVIDIA] qwen4: Port the SM120 single-request stack from the qwen4 branch](https://github.com/sgl-project/sglang/pull/58344) | 0.72 | — | 7 |  |
| 58 | Megatron-LM | 新 PR | [Add fine-grained activation offloading for Gated Delta Net](https://github.com/NVIDIA/Megatron-LM/pull/10637) | 0.72 | — | 9 |  |
| 59 | Megatron-LM | 新 PR | [[recipes] Add Moonlight-16B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10674) | 0.72 | — | 9 |  |
| 60 | SGLang | 新 PR | [[Feat] qwen4: Serve Clef-2 decisions with the joint schema head](https://github.com/sgl-project/sglang/pull/58239) | 0.72 | — | 8 |  |
| 61 | Mooncake | 新 PR | [[Perf][TENT] Batch the RDMA worker's device-selector bookkeeping](https://github.com/kvcache-ai/Mooncake/pull/6506) | 0.72 | — | 9 |  |
| 62 | vLLM | 新 PR | [[ROCm][Attention] Add FlyDSL length-balanced BF16-Q GQA verify attention (hd=128, FP8 KV) and mixed-batch split](https://github.com/vllm-project/vllm/pull/74420) | 0.72 | — | 7 |  |
| 63 | vLLM | 新 PR | [[Perf][MoE] Tune FP8 Triton for RTX PRO 5000 72GB](https://github.com/vllm-project/vllm/pull/74607) | 0.71 | — | 2 |  |
| 64 | vLLM | 新 PR | [[Perf][MRV2] Bypass D2H Copy Engine HoL blocking for small async_copy_to_np via UVA SM writes](https://github.com/vllm-project/vllm/pull/74446) | 0.71 | — | 6 |  |
| 65 | vLLM | 新 PR | [[Feature][DSv4.1] Enable PCP with Mooncake P/D on CUDA](https://github.com/vllm-project/vllm/pull/74478) | 0.71 | — | 6 |  |
| 66 | vLLM | 新 PR | [[Perf][Model] Start experts after the mixer and batch prefill attention calls](https://github.com/vllm-project/vllm/pull/74666) | 0.71 | — | 6 |  |
| 67 | SGLang | 新 PR | [[Perf] [NVIDIA] inkling2: Reduce controller mix JIT specializations](https://github.com/sgl-project/sglang/pull/58434) | 0.71 | 0.60 | 14 | 2 files, +20/-5 |
| 68 | Megatron-LM | 新 PR | [Add checkpoint-coordinate helpers for MFSDP v2 shards](https://github.com/NVIDIA/Megatron-LM/pull/10603) | 0.71 | 0.60 | 35 |  |
| 69 | Megatron-LM | 新 PR | [[recipes] Add MiniMax-M3 native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10678) | 0.71 | — | 7 |  |
| 70 | SGLang | 新 PR | [[Perf] [NVIDIA] DeepSeek-V4.1/decode: Shard vocabulary projections and fuse expert exchange on Hopper](https://github.com/sgl-project/sglang/pull/58436) | 0.71 | — | 2 |  |
| 71 | SGLang | 新 PR | [[Perf] DeepSeek-V4.1/prefill: Batch incoming requests on standalone prefill workers](https://github.com/sgl-project/sglang/pull/58437) | 0.71 | — | 2 |  |
| 72 | Mooncake | 新 PR | [[Perf][Store] Move decoded coro_rpc responses in Store RPC clients instead of deep-copying](https://github.com/kvcache-ai/Mooncake/pull/6481) | 0.71 | — | 9 |  |
| 73 | Mooncake | 新 PR | [[Store] Add IncrementalNodeMap and use incremental linear hashing in ObjectRoute](https://github.com/kvcache-ai/Mooncake/pull/6502) | 0.71 | — | 9 |  |
| 74 | PyTorch | 新 PR | [[cuda] Add caching allocator hooks for parameterized graph replay](https://github.com/pytorch/pytorch/pull/209660) | 0.70 | — | 5 |  |
| 75 | TransformerEngine | 新 PR | [Support Swizzle & Quant Cache for TE Sequential & EP Overlap](https://github.com/NVIDIA/TransformerEngine/pull/4106) | 0.70 | — | 2 |  |
| 76 | vLLM | 新 PR | [[ROCm][Perf] Add group-aligned int4 W4A16 fast path in fused_moe_kernel_gptq_awq](https://github.com/vllm-project/vllm/pull/74496) | 0.70 | — | 5 |  |
| 77 | vLLM | 新 PR | [[XPU] Enable DeepSeek-V4/V4.1 Flash modeling and Token-Parallel Attention with DeepKLOX](https://github.com/vllm-project/vllm/pull/74576) | 0.70 | — | 5 |  |
| 78 | PyTorch | 新 PR | [[FlexGEMM] Support TensorWise and RowWise F.flex_scaled_grouped_mm](https://github.com/pytorch/pytorch/pull/209639) | 0.70 | — | 2 |  |
| 79 | NIXL | 已合入 | [PLUGINS/UCX: add device_api=none to disable the UCX device API](https://github.com/ai-dynamo/nixl/pull/2875) | 0.70 | 0.40 | 47 | 7 files, +147/-6 |
| 80 | SGLang | 新 PR | [[Feat] nemotron_shortcut: Support the breakable prefill CUDA graph](https://github.com/sgl-project/sglang/pull/58105) | 0.70 | — | 5 |  |
| 81 | SGLang | 新 PR | [[Perf] trtllm_mha: Reuse the persistent multi-CTA KV counter in prefill](https://github.com/sgl-project/sglang/pull/58225) | 0.70 | — | 5 |  |
| 82 | SGLang | 新 PR | [[Perf] [NVIDIA] muse-spark: Share one MegaMoE symmetric buffer across expert precisions](https://github.com/sgl-project/sglang/pull/58264) | 0.70 | — | 5 |  |
| 83 | SGLang | 新 PR | [[Feat] [NPU] moe: fast prep path for Ascend MegaMoE ascendc kernel](https://github.com/sgl-project/sglang/pull/58266) | 0.70 | 0.60 | 18 |  |
| 84 | Megatron-LM | 新 PR | [[recipes] Add Llama 3, 3.1 and 3.2 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10673) | 0.70 | — | 5 |  |
| 85 | Megatron-LM | 新 PR | [[recipes] Add K-EXAONE 2.0 native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10677) | 0.70 | — | 5 |  |
| 86 | PyTorch | 新 PR | [[Kineto] Enable CUPTI teardown by default](https://github.com/pytorch/pytorch/pull/209623) | 0.70 | — | 5 |  |
| 87 | vLLM | 新 PR | [[ROCm][Attention] Add FlyDSL length-balanced BF16-KV DSpark sliding-window attention (hd=128)](https://github.com/vllm-project/vllm/pull/74421) | 0.69 | — | 4 |  |
| 88 | vLLM | 新 PR | [[Perf][ROCm][Model] Inkling 2 Mini: conv-state manager, bmm rename, and ROCm recipe](https://github.com/vllm-project/vllm/pull/74353) | 0.69 | 0.60 | 15 |  |
| 89 | SGLang | 新 PR | [[Perf] [Ascend] hicache: Reuse DeepSeek V4 page slot indices across H2D layers](https://github.com/sgl-project/sglang/pull/58442) | 0.69 | 0.60 | 6 |  |
| 90 | SGLang | 新 PR | [[Perf] [AMD] dsv4: Fused TP8 MoE router (gate/hash top-k + stage1 quant + sort) and TP8 aiter tuned rows](https://github.com/sgl-project/sglang/pull/58234) | 0.69 | — | 4 |  |
| 91 | SGLang | 新 PR | [[Perf] gdn: tune recurrent BV launch config for SM80](https://github.com/sgl-project/sglang/pull/58267) | 0.69 | — | 4 |  |
| 92 | SGLang | 新 PR | [[Feat] model/ergo: Support Hopper (SM90) MXFP4 Marlin W4A16 and DP attention all-reduce EP](https://github.com/sgl-project/sglang/pull/58158) | 0.69 | — | 3 |  |
| 93 | SGLang | 新 PR | [[Feat] diffusion: Add the auto-residency ServerArgs overlay and a shared HostPin ledger](https://github.com/sgl-project/sglang/pull/58172) | 0.69 | — | 3 |  |
| 94 | SGLang | 新 PR | [[Perf] sampling: Reuse div_argmax for large unfiltered Gumbel draws](https://github.com/sgl-project/sglang/pull/58365) | 0.69 | — | 1 |  |
| 95 | SGLang | 新 PR | [[Perf] tokenizer: Encode flat logprob and sampling mask buffers directly](https://github.com/sgl-project/sglang/pull/58400) | 0.69 | — | 1 |  |
| 96 | SGLang | 新 PR | [[Perf] logprob: Batch equal-width token ID gathers during decode](https://github.com/sgl-project/sglang/pull/58406) | 0.69 | — | 1 |  |
| 97 | SGLang | 新 PR | [[Perf] [NVIDIA] dsv41: Reuse prefill indexer kernels across request lengths](https://github.com/sgl-project/sglang/pull/58412) | 0.69 | — | 1 |  |
| 98 | SGLang | 新 PR | [[Feat] sgl-router: Add least_prefill policy for DP rank selection](https://github.com/sgl-project/sglang/pull/58456) | 0.69 | — | 1 |  |
| 99 | vLLM | 新 PR | [[Perf][Qwen4Exp] Enable Blackwell FP8 QSA sparse attention and tune Split-K on SM121](https://github.com/vllm-project/vllm/pull/74416) | 0.69 | — | 3 |  |
| 100 | vLLM | 新 PR | [[Perf][Sampler] Cut huge top-p ties in the Triton filter without radix select](https://github.com/vllm-project/vllm/pull/74429) | 0.69 | — | 3 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 7549 tokens · 输出 2319 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-16`；强制重算：加 `--force`。
