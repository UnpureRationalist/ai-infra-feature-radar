# 2026-12-20 · Infra Feature Radar

> 追踪窗口：2026-12-19 00:00 – 2026-12-20 00:00（Asia/Shanghai）
> 扫描 PR 682 条 / Release 1 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 168 条追踪候选 · 已落地/发布 45 条 · 新提案 123 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 0 · PR 1

### 值得看的 PR

- **0.54** [feat(net): backport NIC prefix filter support (#75, #125, #185, #338)](https://github.com/deepseek-ai/3FS/pull/501) — 3FS · 从 main 分支回移 NIC 前缀过滤相关改动，支持监听 bonding NIC、xgbe 网卡以及自定义 TCP NIC 前缀配置。

## 已落地 / 新发布

### 1. [[Bridge] Add Bridge-local DeepSeek-V4.1 conversion](https://github.com/NVIDIA/Megatron-LM/pull/10406)
`Megatron-LM` · 已合入 · @guihong-nv · 模型/架构、训练系统、Kernel/编译

**综合 0.91**（规则 0.96 / LLM 0.80）

> 为 Megatron Bridge 增加新模型家族与 HF 转换路径，便于在 GB300 上训练和部署 DeepSeek-V4.1 类模型。

**摘要**：在 megatron/bridge 下新增 Bridge 本地的 DeepSeek-V4.1 (Flash) 模型、Hugging Face 转换桥和 GB300 训练配方，包含 CSA2 稀疏注意力、单遍 hyper-connections 与 Engram n-gram memory，并复用融合内核。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：模型/架构 / 训练系统；28 评论 / 0 reaction；改动：47 files, +14488/-1；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/10406) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/10406/files)

### 2. [[Perf] quantization: use CUDA group-quant fast path and fuse bias in block INT8 linear](https://github.com/sgl-project/sglang/pull/55880)
`SGLang` · 已合入 · @Ronnie-Rui · Kernel/编译、量化、推理/服务

**综合 0.87**（规则 0.87）

**摘要**：In apply_w8a8_block_int8_linear, activation quantization currently always runs the Triton per_token_group_quant_int8 kernel even on CUDA inputs that meet the alignment and group-size requirements of the faster CUDA sglan…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 量化；22 评论 / 0 reaction；改动：4 files, +279/-8；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/55880) · [Files changed](https://github.com/sgl-project/sglang/pull/55880/files)

### 3. [feat(dsa): Batch-invariant simplified DSA-over-GQA on native FlashInfer path + all-gather CP](https://github.com/NVIDIA/Megatron-LM/pull/10172)
`Megatron-LM` · 已合入 · @YigongQin · 模型/架构、推理/服务、训练系统

**综合 0.86**（规则 0.90 / LLM 0.80）

> 按位一致的稀疏注意力与 CP/THD 打包对训练-推理对齐和长序列扩展很关键，且不引入新依赖或配置项。

**摘要**：使简化版 DSA-over-GQA 在 decode、prefill、混合 batch 和训练间保持 batch-invariant（跨 batch size、token 顺序、step 切分及训练/生成按位一致），并新增 all-gather context parallelism 与 packed THD 序列打包。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：模型/架构 / 推理/服务；18 评论 / 0 reaction；改动：9 files, +2890/-290；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/10172) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/10172/files)

### 4. [[MFSDP v2] Implement a symmetric-memory uneven RS](https://github.com/NVIDIA/Megatron-LM/pull/10230)
`Megatron-LM` · 已合入 · @XiaodaNV · 分布式/通信、Kernel/编译、KV Cache/显存

**综合 0.86**（规则 0.86）

**摘要**：What does this PR do?

Supports uneven-shard DBuffer.reduce_scatter() from symmetric-memory buffers, which previously raised NotImplementedError, behind a symmetric_reduce_scatter helper.

Stacked on #10423 (a fix of sym…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：分布式/通信 / Kernel/编译；17 评论 / 0 reaction；改动：5 files, +402/-37；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/10230) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/10230/files)

### 5. [[Feat] diffusion: Fill the residency warmup record with phases, layer uses and stage timings](https://github.com/sgl-project/sglang/pull/58536)
`SGLang` · 已合入 · @mickqian · Kernel/编译、模型/架构、KV Cache/显存

**综合 0.86**（规则 0.86）

**摘要**：58172 and #58171, which this branch used to carry, are on main, and so is the component transfer rollback it carried from an earlier revision of #58172, which #58560 has since replaced.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 模型/架构；5 评论 / 0 reaction；改动：11 files, +1561/-146；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/58536) · [Files changed](https://github.com/sgl-project/sglang/pull/58536/files)

## 新提案 / 进行中

- **0.82** [[Model] Add Muse Glimmer 1.5 support](https://github.com/vllm-project/vllm/pull/75696) — vLLM · 新 PR — 为 vLLM 新增 Muse Glimmer 1.5 模型支持，包含 1.5 版视觉与视频输入（muse-glimmer-1.5 projector），并支持混合 INT4 全局 / FP16 SWA KV cache（--cache-type-k-swa / --cache-type-v-swa）。
- **0.77** [Speed up the call path in `nn/modules/module.py`, also accelerating direct `module(x)` invocations (Contributed by Benedikt Johannes)](https://github.com/pytorch/pytorch/pull/210326) — PyTorch · 新 PR — 优化 nn.Module 调用路径，从 PyTorch 2.16 起移除热路径上的 tracing-state 检查，加速直接 module(x) 调用。
- **0.76** [Support precision-aware FP16 moments with chunked optimizer state offload](https://github.com/NVIDIA/Megatron-LM/pull/10874) — Megatron-LM · 新 PR — 支持 Transformer Engine FusedAdam 的 precision-aware FP16 优化器 moments（含 fp16/bf16/fp32 混合组合与 --store-param-remainders），并与 --chunked-optimizer-state-offload 组合使用。
- **0.75** [[ROCm][MiniMax-M3.1] Add core amd_kernels target routes for single-node TP4/TP1 serving](https://github.com/vllm-project/vllm/pull/75784) — vLLM · 新 PR — 为 ROCm 上的 MiniMax-M3.1 接入核心 amd_kernels 目标路由（gemm、moe、qkv、attention、indexer、norm），支持单节点 TP4/TP1 与 gfx950 服务。
- **0.75** [[Perf] kernels: Blackwell CuTe-DSL MXFP4 MoE, SM12x b12x MXFP8 linear, and NVLS wide-residual push](https://github.com/sgl-project/sglang/pull/59476) — SGLang · 新 PR — 新增与模型无关的 Blackwell/SM12x kernel 能力：flashinfer_cutedsl 中的 MXFP4 W4A8 MoE（含非门控 clamped_relu2 激活与 SM103a non-SwapAB 大 token prefill 快路径）、SM12x b12x MXFP8 linear，以及 NVLS wide-residual push 通信优化。
- **0.71** [[Model] Mistral5: implement compute_logits_local for batch-sharded sampling](https://github.com/vllm-project/vllm/pull/75713) — vLLM · 新 PR — batch_sharded_sampling_enabled gates --enable-batch-sharded-sampling on hasattr(target_model, "compute_logits_local"). Because neither MistralLarge5ForCausalLM nor MistralLarge5ForConditionalGeneration implements compute…
- **0.71** [[Bridge] Add Kimi-Linear (KimiLinearForCausalLM) conversion](https://github.com/NVIDIA/Megatron-LM/pull/10868) — Megatron-LM · 新 PR — What does this PR do?

Adds Hugging Face ↔ Megatron conversion for Kimi-Linear (KimiLinearForCausalLM, e.g. moonshotai/Kimi-Linear-48B-A3B-Instruct) as a Megatron Core HybridModel.
Issue tracking

Linked issue: #10867
Ch…
- **0.70** [[Perf][KVConnector] Opt in to pre_forward async KV loads](https://github.com/vllm-project/vllm/pull/75726) — vLLM · 新 PR — Follow-up to #53333. Adds a read-only opt-in property KVConnectorBase_V1.start_load_kv_before_forward (default False, zero user config) so connectors whose start_load_kv() only enqueues onto background loops/queues ( boo…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | Megatron-LM | 已合入 | [[Bridge] Add Bridge-local DeepSeek-V4.1 conversion](https://github.com/NVIDIA/Megatron-LM/pull/10406) | 0.91 | 0.80 | 28 | 47 files, +14488/-1 |
| 2 | SGLang | 已合入 | [[Perf] quantization: use CUDA group-quant fast path and fuse bias in block INT8 linear](https://github.com/sgl-project/sglang/pull/55880) | 0.87 | — | 22 | 4 files, +279/-8 |
| 3 | Megatron-LM | 已合入 | [feat(dsa): Batch-invariant simplified DSA-over-GQA on native FlashInfer path + all-gather CP](https://github.com/NVIDIA/Megatron-LM/pull/10172) | 0.86 | 0.80 | 18 | 9 files, +2890/-290 |
| 4 | Megatron-LM | 已合入 | [[MFSDP v2] Implement a symmetric-memory uneven RS](https://github.com/NVIDIA/Megatron-LM/pull/10230) | 0.86 | — | 17 | 5 files, +402/-37 |
| 5 | SGLang | 已合入 | [[Feat] diffusion: Fill the residency warmup record with phases, layer uses and stage timings](https://github.com/sgl-project/sglang/pull/58536) | 0.86 | — | 5 | 11 files, +1561/-146 |
| 6 | SGLang | 已合入 | [[Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | 0.86 | — | 7 | 11 files, +974/-32 |
| 7 | SGLang | 已合入 | [[Perf] [Ascend] hicache: Reuse DeepSeek V4 page slot indices across H2D layers](https://github.com/sgl-project/sglang/pull/58442) | 0.86 | — | 6 | 5 files, +240/-56 |
| 8 | SGLang | 已合入 | [[Feat] kda: support a bf16 recurrent state in fused decode](https://github.com/sgl-project/sglang/pull/54885) | 0.85 | 0.80 | 28 | 6 files, +200/-54 |
| 9 | Megatron-LM | 已合入 | [Add speculative-sampling primitives to the sampling backends](https://github.com/NVIDIA/Megatron-LM/pull/10461) | 0.85 | 0.80 | 21 | 6 files, +742/-31 |
| 10 | Megatron-LM | 已合入 | [[recipes] Add Muse Spark Open and Nemotron-3/3.5 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10761) | 0.85 | — | 10 | 5 files, +1298/-31 |
| 11 | Megatron-LM | 已合入 | [feat(dsa-gqa): support tensor and sequence parallelism in training](https://github.com/NVIDIA/Megatron-LM/pull/10291) | 0.85 | 0.80 | 17 | 7 files, +899/-55 |
| 12 | Megatron-LM | 已合入 | [[recipes] Add Inkling 2 Small native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10676) | 0.84 | — | 11 | 4 files, +727/-27 |
| 13 | Megatron-LM | 已合入 | [[recipes] Add DeepSeek-V4 pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10817) | 0.84 | — | 10 | 5 files, +617/-0 |
| 14 | SGLang | 已合入 | [[Feat] moe: Enable FlashInfer MegaMoE on Rubin](https://github.com/sgl-project/sglang/pull/57345) | 0.83 | — | 9 | 4 files, +281/-80 |
| 15 | Megatron-LM | 已合入 | [[recipes] Add Qwen3.5-35B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10735) | 0.83 | — | 12 | 2 files, +542/-21 |
| 16 | TransformerEngine | 已合入 | [[PyTorch] Add NVFP4 UE5M3 single-level weight/activation zoo factory](https://github.com/NVIDIA/TransformerEngine/pull/4134) | 0.83 | — | 3 | 4 files, +379/-25 |
| 17 | vLLM | 新 PR | [[Model] Add Muse Glimmer 1.5 support](https://github.com/vllm-project/vllm/pull/75696) | 0.82 | 0.80 | 8 | 5 files, +721/-78 |
| 18 | SGLang | 已合入 | [[Perf] [NPU] MiniMax-H3: Optimize video VAE normalization and RoPE](https://github.com/sgl-project/sglang/pull/55070) | 0.81 | — | 7 | 6 files, +63/-23 |
| 19 | Megatron-LM | 已合入 | [[recipes] Add Beam native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10675) | 0.81 | — | 10 | 2 files, +178/-20 |
| 20 | Megatron-LM | 已合入 | [[recipes] Add Moonlight-16B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10674) | 0.81 | — | 9 | 2 files, +212/-6 |
| 21 | Megatron-LM | 已合入 | [feat: add phased model support skill and training verification](https://github.com/NVIDIA/Megatron-LM/pull/10446) | 0.80 | 0.60 | 25 | 11 files, +2055/-0 |
| 22 | SGLang | 已合入 | [[Perf] schedule_policies: replace simulated RadixCache with hash set for in-batch prefix caching](https://github.com/sgl-project/sglang/pull/57508) | 0.80 | — | 6 | 3 files, +148/-32 |
| 23 | SGLang | 已合入 | [[Feat] jinaocr: Add model support](https://github.com/sgl-project/sglang/pull/49952) | 0.80 | 0.60 | 15 | 11 files, +464/-3 |
| 24 | SGLang | 已合入 | [[Perf] [NPU] MiniMax-H3: optimize MiniMax-H3 audio VAE decoding](https://github.com/sgl-project/sglang/pull/58724) | 0.80 | — | 8 | 2 files, +85/-1 |
| 25 | SGLang | 已合入 | [[Perf] pd: Async D2H for prefill EAGLE/MTP draft inputs and DSA/Mamba state indices](https://github.com/sgl-project/sglang/pull/54891) | 0.79 | 0.60 | 38 | 6 files, +364/-66 |
| 26 | Megatron-LM | 已合入 | [[recipes] Add MiniMax-M3 native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10678) | 0.79 | — | 7 | 2 files, +91/-11 |
| 27 | Megatron-LM | 已合入 | [Support caller-supplied row norm recipes in the distributed optimizer](https://github.com/NVIDIA/Megatron-LM/pull/10299) | 0.79 | 0.60 | 19 | 9 files, +1196/-169 |
| 28 | Megatron-LM | 已合入 | [Add checkpoint-coordinate helpers for MFSDP v2 shards](https://github.com/NVIDIA/Megatron-LM/pull/10603) | 0.78 | 0.60 | 35 | 4 files, +379/-8 |
| 29 | SGLang | 已合入 | [[Feat] server_args: Decide automatic KV sizing in one module with a validated allowlist (4/6)](https://github.com/sgl-project/sglang/pull/55305) | 0.78 | 0.60 | 8 | 13 files, +578/-255 |
| 30 | vLLM | 已合入 | [[Feature][Spec Decode] Add short-form launch support for LiLiCorr Speculators config-format](https://github.com/vllm-project/vllm/pull/75008) | 0.77 | — | 5 |  |
| 31 | SGLang | 已合入 | [[Perf] KVShard: Eliminate host syncs in extend and KV write planning](https://github.com/sgl-project/sglang/pull/57942) | 0.77 | — | 4 |  |
| 32 | PyTorch | 新 PR | [Speed up the call path in `nn/modules/module.py`, also accelerating direct `module(x)` invocations (Contributed by Benedikt Johannes)](https://github.com/pytorch/pytorch/pull/210326) | 0.77 | 0.80 | 12 |  |
| 33 | Megatron-LM | 已合入 | [[recipes] Add Llama 3, 3.1 and 3.2 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10673) | 0.77 | — | 5 |  |
| 34 | Megatron-LM | 已合入 | [[recipes] Add K-EXAONE 2.0 native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10677) | 0.77 | — | 5 |  |
| 35 | Megatron-LM | 已合入 | [[recipes] Add GLM-5 and GLM-5.2 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10737) | 0.77 | — | 5 |  |
| 36 | Megatron-LM | 新 PR | [Support precision-aware FP16 moments with chunked optimizer state offload](https://github.com/NVIDIA/Megatron-LM/pull/10874) | 0.76 | 0.80 | 15 |  |
| 37 | vLLM | 已合入 | [[Recipe] Add PrimeIntellect/INTELLECT-4](https://github.com/vllm-project/vllm/pull/75484) | 0.76 | — | 3 |  |
| 38 | vLLM | 新 PR | [[ROCm][MiniMax-M3.1] Add core amd_kernels target routes for single-node TP4/TP1 serving](https://github.com/vllm-project/vllm/pull/75784) | 0.75 | 0.80 | 8 |  |
| 39 | SGLang | 新 PR | [[Perf] kernels: Blackwell CuTe-DSL MXFP4 MoE, SM12x b12x MXFP8 linear, and NVLS wide-residual push](https://github.com/sgl-project/sglang/pull/59476) | 0.75 | 0.80 | 7 |  |
| 40 | SGLang | 已合入 | [[Perf] diffusion: Reduce Wan LoRA, Hunyuan3D and LTX-2 denoising overhead](https://github.com/sgl-project/sglang/pull/59178) | 0.75 | — | 2 |  |
| 41 | LMCache | 已合入 | [[MP][L2] Add a read-only fsck for the FS L2 directory](https://github.com/LMCache/LMCache/pull/7329) | 0.75 | — | 4 |  |
| 42 | SGLang | 已合入 | [[Perf] mem_cache: Pin Band page IDs on supported accelerators](https://github.com/sgl-project/sglang/pull/55480) | 0.74 | — | 2 |  |
| 43 | vLLM | 已合入 | [[ROCm][Perf][DSv4.1] Opt-in FP8 target LM head shared with the DSpark](https://github.com/vllm-project/vllm/pull/73133) | 0.74 | — | 14 |  |
| 44 | TransformerEngine | Release | [v2.22.0](https://github.com/NVIDIA/TransformerEngine/releases/tag/v2.22.0) | 0.74 | — | 0 |  |
| 45 | SGLang | 已合入 | [[Feat] sgl-router: Consume per-rank concrete KV-event endpoints for multi-node DP discovery](https://github.com/sgl-project/sglang/pull/59488) | 0.73 | — | 1 |  |
| 46 | vLLM | 已合入 | [[Renderer][Entrypoint] Separate RawChatParams from ChatParams](https://github.com/vllm-project/vllm/pull/75523) | 0.72 | — | 3 |  |
| 47 | vLLM | 新 PR | [[Model] Mistral5: implement compute_logits_local for batch-sharded sampling](https://github.com/vllm-project/vllm/pull/75713) | 0.71 | — | 2 |  |
| 48 | Megatron-LM | 新 PR | [[Bridge] Add Kimi-Linear (KimiLinearForCausalLM) conversion](https://github.com/NVIDIA/Megatron-LM/pull/10868) | 0.71 | — | 7 |  |
| 49 | Megatron-LM | 已合入 | [[recipes] Add EXAONE 4.5 VL 33B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10736) | 0.70 | 0.40 | 12 | 8 files, +1111/-19 |
| 50 | vLLM | 新 PR | [[Perf][KVConnector] Opt in to pre_forward async KV loads](https://github.com/vllm-project/vllm/pull/75726) | 0.70 | — | 5 |  |
| 51 | SGLang | 已合入 | [[Feat] diffusion: Add allocation limits, a step-count fit, and measured H2D bandwidth to the residency planner](https://github.com/sgl-project/sglang/pull/58535) | 0.70 | — | 0 |  |
| 52 | SGLang | 已合入 | [[Perf] diffusion: Replay one-pass RMSNorm and fused Anima RMSNorm + RoPE launches](https://github.com/sgl-project/sglang/pull/59257) | 0.70 | — | 0 |  |
| 53 | SGLang | 已合入 | [[Perf] logprob: Stage the token-id index through pinned memory](https://github.com/sgl-project/sglang/pull/59491) | 0.70 | — | 0 |  |
| 54 | SGLang | 新 PR | [[Feat] deepseek: Accept the DeepSeek API spelling of chat prefix completion](https://github.com/sgl-project/sglang/pull/59665) | 0.70 | 0.60 | 14 |  |
| 55 | SGLang | 新 PR | [[Perf] [AMD] minimax: Speed up index scoring and capture the DSpark draft graph on gfx942](https://github.com/sgl-project/sglang/pull/59596) | 0.69 | — | 4 |  |
| 56 | SGLang | 新 PR | [[Feat] muse-glimmer: Add Muse Glimmer 1.5 support](https://github.com/sgl-project/sglang/pull/59635) | 0.69 | — | 3 |  |
| 57 | SGLang | 新 PR | [[Perf] [NVIDIA] moe: Add SM100/SM103 JIT MXFP4 prefill MoE kernel behind SGLANG_USE_CUDA_MXFP4_PREFILL_MOE](https://github.com/sgl-project/sglang/pull/59662) | 0.69 | — | 3 |  |
| 58 | SGLang | 新 PR | [[Perf] [NVIDIA] moe: Add L20 block-FP8 Triton configs for Qwen4-35B-A3B (TP1/TP2/TP4)](https://github.com/sgl-project/sglang/pull/59549) | 0.69 | — | 1 |  |
| 59 | vLLM | 新 PR | [[Perf] Add SM90 skinny GEMM plans for Muse Glimmer](https://github.com/vllm-project/vllm/pull/75675) | 0.69 | — | 3 |  |
| 60 | SGLang | 新 PR | [[Perf] DeepSeek: Use tensor all-gather for equal-sized CUDA MoE output shards](https://github.com/sgl-project/sglang/pull/59461) | 0.68 | — | 3 |  |
| 61 | SGLang | 新 PR | [[Feat] distributed: Add HostShmAllreduce JIT fallback for non-P2P ROCm and CUDA multi-GPU](https://github.com/sgl-project/sglang/pull/59606) | 0.68 | — | 3 |  |
| 62 | SGLang | 新 PR | [[Perf] [GH200] DeepSeek-v4.1-Flash-1214: Support pinned CPU memory for MoE weight staging and Engram copies](https://github.com/sgl-project/sglang/pull/59642) | 0.68 | — | 3 |  |
| 63 | SGLang | 新 PR | [[Perf] serving: Fast Tekken/meteorjson streaming, batched ITL metrics, and reasoning_effort](https://github.com/sgl-project/sglang/pull/59475) | 0.68 | 0.60 | 8 |  |
| 64 | SGLang | 新 PR | [[Perf] step5: Fuse silu_clamp_and_mul and attention head sigmoid gate](https://github.com/sgl-project/sglang/pull/59578) | 0.68 | 0.60 | 8 |  |
| 65 | SGLang | 新 PR | [[Feat] scheduler: Add opt-in ignore_stop_in_reasoning (Anthropic default) with exact stop trim](https://github.com/sgl-project/sglang/pull/59451) | 0.68 | — | 2 |  |
| 66 | PyTorch | 新 PR | [[Stable ABI] Use a typed C shim for torch::stable::empty](https://github.com/pytorch/pytorch/pull/210261) | 0.68 | — | 3 |  |
| 67 | PyTorch | 新 PR | [[distributed] Allow RuntimeEstimator to use a GPU datasheet on CPU-only machines](https://github.com/pytorch/pytorch/pull/210269) | 0.68 | — | 3 |  |
| 68 | PyTorch | 新 PR | [[c10d][fr] Support partial-rank matching and majority culprit attribution](https://github.com/pytorch/pytorch/pull/210251) | 0.67 | — | 2 |  |
| 69 | vLLM | 新 PR | [[Perf][Qwen4Exp] Add SM86 skinny GEMM plans for Qwen4-35B-A3B](https://github.com/vllm-project/vllm/pull/75631) | 0.67 | — | 2 |  |
| 70 | Mooncake | 新 PR | [[Perf][TENT] Spread large single-slice RDMA requests across workers](https://github.com/kvcache-ai/Mooncake/pull/6646) | 0.67 | — | 3 |  |
| 71 | vLLM | 新 PR | [[ROCm][MiniMax-M3.1] Add amd_kernels routes for single-node TP4/TP1 serving](https://github.com/vllm-project/vllm/pull/75777) | 0.66 | — | 1 |  |
| 72 | SGLang | 新 PR | [[Perf] small_copy: Compile one Triton kernel for every batch size](https://github.com/sgl-project/sglang/pull/59533) | 0.66 | — | 1 |  |
| 73 | PyTorch | 新 PR | [Use ldexp_self_backward with clamped fallback in frexp/ldexp derivatives](https://github.com/pytorch/pytorch/pull/210353) | 0.66 | — | 14 |  |
| 74 | vLLM | 新 PR | [[Perf][Core] Reduce TTFT for back-to-back prefills on NVIDIA CC](https://github.com/vllm-project/vllm/pull/75644) | 0.66 | — | 1 |  |
| 75 | vLLM | 新 PR | [[ROCm][Model] Support NVFP4 Qwen4Exp PLE tables on ROCm](https://github.com/vllm-project/vllm/pull/75659) | 0.66 | — | 1 |  |
| 76 | vLLM | 新 PR | [[ROCm][Perf][Inkling2] Add support to use Unified attention from AITER](https://github.com/vllm-project/vllm/pull/75687) | 0.66 | — | 1 |  |
| 77 | vLLM | 新 PR | [[Perf][Spec Decode] Improve acceptance estimator temperature scaling: up to 12% decode gain](https://github.com/vllm-project/vllm/pull/75692) | 0.66 | — | 1 |  |
| 78 | vLLM | 新 PR | [[Perf][Quantization] Add hybrid Triton dequant-then-cuBLAS fast path for Marlin prefill](https://github.com/vllm-project/vllm/pull/75695) | 0.66 | — | 1 |  |
| 79 | vLLM | 新 PR | [[Feature] Support prefix_match_unit Autotune for Hybrid Models](https://github.com/vllm-project/vllm/pull/75743) | 0.66 | — | 1 |  |
| 80 | vLLM | 新 PR | [[Perf][Spec Decode] Skip masked and zero-prefix vocab blocks in block verification residual mass kernel](https://github.com/vllm-project/vllm/pull/75765) | 0.66 | — | 1 |  |
| 81 | vLLM | 新 PR | [[Perf][Frontend] Fast-path integer array validation in validate_token_ids](https://github.com/vllm-project/vllm/pull/75774) | 0.66 | — | 1 |  |
| 82 | vLLM | 新 PR | [[Perf][Kernel] Vectorize concat_and_cache_mla and concat_and_cache_ml…](https://github.com/vllm-project/vllm/pull/75781) | 0.66 | — | 1 |  |
| 83 | vLLM | 新 PR | [[Perf][Kernel] Read row-strided gates in Triton GDN decode](https://github.com/vllm-project/vllm/pull/75796) | 0.66 | — | 1 |  |
| 84 | vLLM | 新 PR | [[ROCm][Perf] Add tuned W8A8 block-FP8 GEMM configs for AMD Radeon R9700 (Muse-Glimmer-1.5 TP=2)](https://github.com/vllm-project/vllm/pull/75801) | 0.66 | — | 1 |  |
| 85 | vLLM | 新 PR | [[Perf][MoE] Increase token parallelism in DeepGEMM expert gather](https://github.com/vllm-project/vllm/pull/75830) | 0.66 | — | 1 |  |
| 86 | vLLM | 新 PR | [[Perf][MRV2] Reuse the logprob token ID kernel across top-k counts](https://github.com/vllm-project/vllm/pull/75842) | 0.66 | — | 1 |  |
| 87 | vLLM | 新 PR | [[Perf][Batch Invariance] Pick SM89 FP8 CUTLASS tiles by batch size](https://github.com/vllm-project/vllm/pull/75845) | 0.66 | — | 1 |  |
| 88 | vLLM | 新 PR | [[Perf][Tokenizer] Parallelize long HF fast tokenization on added-token boundaries](https://github.com/vllm-project/vllm/pull/75848) | 0.66 | — | 1 |  |
| 89 | vLLM | 新 PR | [[ROCm][Perf] AITER FA: opt-in OPUS kernel for full-attention extends](https://github.com/vllm-project/vllm/pull/75766) | 0.66 | — | 8 |  |
| 90 | SGLang | 新 PR | [[Perf] [AMD] minimax: Extend two gfx950-measured ROCm sparse-backend gates to gfx942](https://github.com/sgl-project/sglang/pull/59450) | 0.65 | — | 1 |  |
| 91 | SGLang | 新 PR | [[Perf] sampling: Fuse in-place decode sampling penalties into a CUDA JIT kernel](https://github.com/sgl-project/sglang/pull/59458) | 0.65 | — | 1 |  |
| 92 | SGLang | 新 PR | [[Perf] [NVIDIA] rmsnorm: Tune 16B schedule and enable JIT RMSNorm on SM89/SM90](https://github.com/sgl-project/sglang/pull/59489) | 0.65 | — | 1 |  |
| 93 | SGLang | 新 PR | [[Perf] sampling: Avoid materializing full-vocab logprobs on output logprob paths](https://github.com/sgl-project/sglang/pull/59502) | 0.65 | — | 1 |  |
| 94 | SGLang | 新 PR | [[Perf] speculative: Skip unread mask fills and bound EAGLE zero-step mask allocation](https://github.com/sgl-project/sglang/pull/59568) | 0.65 | — | 1 |  |
| 95 | SGLang | 新 PR | [[ROCm] Enable Triton target-only speculative sampling on gfx942](https://github.com/sgl-project/sglang/pull/59585) | 0.65 | — | 1 |  |
| 96 | PyTorch | 新 PR | [[dynamo][benchmarks] Add the SD3.5 Medium pipeline and workload overrides](https://github.com/pytorch/pytorch/pull/210310) | 0.65 | — | 1 |  |
| 97 | verl | 新 PR | [[1/4][ckpt] feat: add vllm-free sparse_disk/2 bitwise-XOR and SDZ1 delta codec](https://github.com/verl-project/verl/pull/9366) | 0.65 | — | 1 |  |
| 98 | verl | 新 PR | [[2/4][rollout, trainer, cfg, ckpt] feat: support standalone external vLLM rollout endpoints](https://github.com/verl-project/verl/pull/9367) | 0.65 | — | 1 |  |
| 99 | verl | 新 PR | [[3/4][ckpt, rollout, vllm] feat: add standalone remote rollout service and vllm_remote_delta engine](https://github.com/verl-project/verl/pull/9368) | 0.65 | — | 1 |  |
| 100 | verl | 新 PR | [[ckpt, vllm, hardware] feat: use Ascend IPC for colocated weight sync on NPU](https://github.com/verl-project/verl/pull/9370) | 0.64 | — | 1 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 7524 tokens · 输出 2423 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-20`；强制重算：加 `--force`。
