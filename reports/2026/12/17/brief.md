# 2026-12-17 · Infra Feature Radar

> 追踪窗口：2026-12-16 00:00 – 2026-12-17 00:00（Asia/Shanghai）
> 扫描 PR 979 条 / Release 1 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 197 条追踪候选 · 已落地/发布 47 条 · 新提案 150 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 1 · PR 2

### 新 Release

- **v0.3.0-rc.3** — v0.3.0-rc.3 默认启用自动电脑操作（CUA）插件并改进智能体与用户引导，优化 CUA 投屏预览与虚拟指针轨迹显示，并修复聊天模式多余工具、macOS 截图选中虚拟指针及 Windows 按键释放等问题。

### 值得看的 PR

- **0.61** [feat(comm): support L0 EID mesh topology and HCCL UBMEM fallback](https://github.com/deepseek-ai/DeepEP-Ascend/pull/36) — DeepEP-Ascend · 为仅暴露 scale-up net_layer 0 的 Ascend 950 全 mesh 平台增加 UBMEM-only buffer 的 HCCL 回退路径，通过 use_scaleup_jetties 开关跳过 scale-up jetty 探测，同时保持 CLOS layer-1、scale-out 与设备 kernel 不变。
- **0.57** [[Ascend] Support 28-core devices in sparse attention](https://github.com/deepseek-ai/FlashMLA/pull/267) — FlashMLA · 将 Ascend 稀疏注意力 launcher 从固定 32 个 AI core 改为使用主机上报的可用 core 数，校验其可被 head split 数整除，并按实际 block 数推导 query stride 与预取大小，支持 28 核设备。

## 已落地 / 新发布

### 1. [[PEFT 1] Add native LoRA modules and training integration](https://github.com/NVIDIA/Megatron-LM/pull/9765)
`Megatron-LM` · 已合入 · @cuichenx · 训练系统、模型/架构、Kernel/编译

**综合 0.98**（规则 0.97 / LLM 1.00）

> 原生 PEFT 集成让大模型微调无需外部框架，涉及并行分片、专家梯度同步和 checkpoint 兼容，是训练基础设施的重要能力。

**摘要**：将可复用的 LoRA 模块迁入 Megatron Core，并在训练侧新增原生 LoRA 配置、目标层选择与冻结、重计算钩子、基座加载及 adapter-only checkpoint 选择，支持并行/专家 adapter 与权重合并。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：训练系统 / 模型/架构；113 评论 / 0 reaction；改动：40 files, +7910/-59；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/9765) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/9765/files)

### 2. [[Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892)
`SGLang` · 已合入 · @JinyanYi · 推理/服务、Kernel/编译、量化

**综合 0.90**（规则 0.95 / LLM 0.80）

> 稀疏 KV offload 与 FP8 打包直接影响长上下文推理的显存占用和传输效率，是 NPU 推理栈的关键优化。

**摘要**：在 arch35 NPU 上为 GLM-5.2 增加 packed FP8（C8）稀疏 KV offload，使用 656 字节打包 KV 行支持常驻存储、host offload 及 prefill/decode 传输，并接入量化 LIM 与 CopySFA 解码路径。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / Kernel/编译；20 评论 / 0 reaction；改动：40 files, +2773/-1115；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/55892) · [Files changed](https://github.com/sgl-project/sglang/pull/55892/files)

### 3. [Support canonical cuDNN grouped MLP with GTP and Megatron FSDP](https://github.com/NVIDIA/Megatron-LM/pull/9340)
`Megatron-LM` · 已合入 · @zhongbozhu · 训练系统、量化、Kernel/编译

**综合 0.89**（规则 0.94 / LLM 0.80）

> 在保持参数与优化器状态常规布局的同时启用 grouped GEMM 融合，可降低 MoE/MLP 训练开销并简化精度配置。

**摘要**：支持 canonical [all gate | all up] 布局的 cuDNN grouped SwiGLU，覆盖 routed、shared 和 dense MLP 路径，并兼容 GTP 与 Megatron FSDP 分片。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：训练系统 / 量化；27 评论 / 0 reaction；改动：23 files, +2063/-257；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/9340) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/9340/files)

### 4. [[Perf] moe: Load fused expert tensors in one copy](https://github.com/sgl-project/sglang/pull/51581)
`SGLang` · 已合入 · @emmericp · 量化、Kernel/编译、训练系统

**综合 0.89**（规则 0.89）

**摘要**：Checkpoints and weight updates that carry the routed experts stacked in one tensor per projection (e.g. experts.gate_up_proj / experts.down_proj in Qwen3.5) are loaded with one FusedMoE.weight_loader call per expert: 256…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / Kernel/编译；17 评论 / 0 reaction；改动：10 files, +567/-130；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/51581) · [Files changed](https://github.com/sgl-project/sglang/pull/51581/files)

### 5. [Add batch-invariant GDN and GDP training and inference](https://github.com/NVIDIA/Megatron-LM/pull/7917)
`Megatron-LM` · 已合入 · @wdykas · 推理/服务、训练系统、Kernel/编译

**综合 0.88**（规则 0.92 / LLM 0.80）

> 训练与推理数值一致性对 RL/在线服务中的 log-prob 对齐至关重要，新 Triton 内核固定舍入与归约顺序实现可复现性。

**摘要**：为 GDN 和 GDP 层新增可选的 bit-exact BF16 路径，通过 batch_invariant_mode 与 gdp_batch_invariant_block_size 使训练、prefill 和 decode 计算结果一致，不受 batch 组成、chunk 边界或 CUDA graph 影响。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / 训练系统；16 评论 / 0 reaction；改动：23 files, +3892/-64；项目优先级 0.95

[打开 GitHub](https://github.com/NVIDIA/Megatron-LM/pull/7917) · [Files changed](https://github.com/NVIDIA/Megatron-LM/pull/7917/files)

## 新提案 / 进行中

- **0.77** [[Feat] moe: Add Mooncake Elastic EP scale-down and fault polling support](https://github.com/sgl-project/sglang/pull/58644) — SGLang · 新 PR — 为 Mooncake A2A 后端新增 Elastic EP 缩容与基于心跳去抖的 rank 故障轮询支持，包括 peer 断开、未接线 rank 屏蔽、barrier 路由及 CUDA graph 复用与缩容后重新加入。
- **0.76** [feat(bridge): add xiaomi-mimo V2.6 Flash RL text model support](https://github.com/NVIDIA/Megatron-LM/pull/10729) — Megatron-LM · 新 PR — 为 xiaomi-mimo V2.6 Flash RL 文本骨干新增 Megatron Bridge 支持，可导入 FP8/MXFP4 权重为 BF16 HybridModel 并导出 HF 与原生 Megatron checkpoint，采用 TE fused attention、非对称 Q/K-V 维度、部分 RoPE 与冻结 attention sink。
- **0.76** [[PyTorch][Common] Add flat-bucket Adam multi-tensor kernels](https://github.com/NVIDIA/TransformerEngine/pull/4116) — TransformerEngine · 新 PR — 新增 multi_tensor_adam_flat 及其可被 CUDA graph 捕获的变体，单次 kernel launch 即可对按参数组分段的 flat buffer 原地执行 Adam，支持 BF16/FP16/FP32 梯度、可选 clip 标量缩放、FP32 master 参数与动量更新及模型精度参数回写。
- **0.73** [Add Philox stochastic rounding for 16-bit (BF16/FP16) parameters in FusedAdam](https://github.com/NVIDIA/TransformerEngine/pull/4118) — TransformerEngine · 新 PR — @humansand

Adds opt-in Philox stochastic rounding (stochastic_rounding=True) across all 16-bit (BF16 and FP16) parameter paths in transformer_engine.pytorch.optimizers.FusedAdam, with reusable stochastic-rounding header…
- **0.73** [[ROCm][Sampler] Two-pass top-p route for small top-p batches on gfx950](https://github.com/vllm-project/vllm/pull/74752) — vLLM · 新 PR — On ROCm, the Triton top-k/top-p filter has two speeds. A batch where every top-p row's nucleus fits the selection tier is cut in about 50 us.…
- **0.73** [[XPU][EC] Enable host memory pinning on XPU](https://github.com/vllm-project/vllm/pull/74931) — vLLM · 新 PR — Purpose

Enable Intel XPU host memory pinning for ECSharedRegion so ECCPUConnector uses pinned DMA on XPU instead of silently falling back to unpinned DMA.
Test Plan

Verified on Intel Arc Pro B60 (24GB XPU):
1.…
- **0.73** [[recipes] Add Qwen3.5-35B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10735) — Megatron-LM · 新 PR — What does this PR do?

Add native SFT recipes for Qwen3.5-35B-A3B to megatron/bridge/models/qwen/qwen35/recipes/gb200/qwen35.py, next to its pretraining recipes, ported from Megatron Bridge's four GB200 Qwen3.5-35B-A3B t…
- **0.73** [[recipes] Add EXAONE 4.5 VL 33B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10736) — Megatron-LM · 新 PR — What does this PR do?

Add a native Megatron-LM SFT recipe for EXAONE 4.5 VL 33B, exaone45_vl_33b_sft_16gpu_h100_bf16_config, and a collator for EXAONE 4.5's processor.…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | Megatron-LM | 已合入 | [[PEFT 1] Add native LoRA modules and training integration](https://github.com/NVIDIA/Megatron-LM/pull/9765) | 0.98 | 1.00 | 113 | 40 files, +7910/-59 |
| 2 | SGLang | 已合入 | [[Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | 0.90 | 0.80 | 20 | 40 files, +2773/-1115 |
| 3 | Megatron-LM | 已合入 | [Support canonical cuDNN grouped MLP with GTP and Megatron FSDP](https://github.com/NVIDIA/Megatron-LM/pull/9340) | 0.89 | 0.80 | 27 | 23 files, +2063/-257 |
| 4 | SGLang | 已合入 | [[Perf] moe: Load fused expert tensors in one copy](https://github.com/sgl-project/sglang/pull/51581) | 0.89 | — | 17 | 10 files, +567/-130 |
| 5 | Megatron-LM | 已合入 | [Add batch-invariant GDN and GDP training and inference](https://github.com/NVIDIA/Megatron-LM/pull/7917) | 0.88 | 0.80 | 16 | 23 files, +3892/-64 |
| 6 | TransformerEngine | 已合入 | [[Common] Enable EP with FP32/FP16 payload dtypes](https://github.com/NVIDIA/TransformerEngine/pull/3558) | 0.88 | — | 9 | 9 files, +141/-35 |
| 7 | SGLang | 已合入 | [[Perf] [NVIDIA] mhc: Add SM103a early-PDL post-combine-norm decode kernel](https://github.com/sgl-project/sglang/pull/56632) | 0.88 | — | 12 | 7 files, +970/-0 |
| 8 | SGLang | 已合入 | [[Feat] model/ergo: [sglang-miles] Port Ergo LoRA (attention, shared, DeepGEMM MXFP8 routed) and online-MXFP8 in-place reload](https://github.com/sgl-project/sglang/pull/58423) | 0.87 | — | 8 | 15 files, +493/-77 |
| 9 | Megatron-LM | 已合入 | [Add page-contiguous copy to the MoE paged stash](https://github.com/NVIDIA/Megatron-LM/pull/8589) | 0.87 | — | 15 | 7 files, +643/-38 |
| 10 | Mooncake | 已合入 | [[TransferEngine][TENT] Enable parallel submission for transfer_sync_arrays API](https://github.com/kvcache-ai/Mooncake/pull/6445) | 0.86 | — | 10 | 12 files, +1253/-558 |
| 11 | SGLang | 已合入 | [[Perf] [NVIDIA] dsv41-flash: Decode paged Indexer fp4 keys to bf16 with packed PTX](https://github.com/sgl-project/sglang/pull/53503) | 0.86 | — | 26 | 3 files, +167/-25 |
| 12 | Mooncake | 已合入 | [[Store] Add weight lineage metadata and revision fencing](https://github.com/kvcache-ai/Mooncake/pull/6298) | 0.86 | 0.80 | 15 | 14 files, +1949/-120 |
| 13 | TransformerEngine | 已合入 | [Grad fan-in feature support via input passthrough autograd](https://github.com/NVIDIA/TransformerEngine/pull/4067) | 0.86 | — | 4 | 10 files, +400/-47 |
| 14 | SGLang | 已合入 | [[Feat] [AMD] ergo: Enable ergo mxfp4 checkpoint with tep on gfx950](https://github.com/sgl-project/sglang/pull/58301) | 0.86 | 0.80 | 7 | 8 files, +571/-8 |
| 15 | SGLang | 已合入 | [[Perf] diffusion/qwen-image-2.1: Build the VAE decoder's JIT modules together at mount](https://github.com/sgl-project/sglang/pull/52638) | 0.86 | — | 19 | 5 files, +155/-3 |
| 16 | SGLang | 已合入 | [[Feat] dflash: Serve drafts narrower than the target](https://github.com/sgl-project/sglang/pull/54229) | 0.86 | 0.80 | 22 | 9 files, +337/-13 |
| 17 | Megatron-LM | 已合入 | [[recipes] Add Muse Spark Open native pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10430) | 0.85 | — | 11 | 6 files, +784/-6 |
| 18 | Mooncake | 已合入 | [[Perf][TENT] Reduce per-slice allocations and CQ locking in Slab and RDMA dataplane](https://github.com/kvcache-ai/Mooncake/pull/6191) | 0.85 | — | 9 | 8 files, +876/-87 |
| 19 | SGLang | 已合入 | [[Perf] [NVIDIA] muse-spark: TF32 cluster split-K GEMM for the decode router logits](https://github.com/sgl-project/sglang/pull/47636) | 0.85 | — | 19 | 3 files, +256/-0 |
| 20 | SGLang | 已合入 | [[Feat] scheduler: Include per-request time stats in scheduler outputs without enable_metrics](https://github.com/sgl-project/sglang/pull/48679) | 0.84 | — | 11 | 6 files, +143/-32 |
| 21 | TransformerEngine | 已合入 | [[Common] Add a register-resident CuTeDSL kernel for gated MXFP8 activations](https://github.com/NVIDIA/TransformerEngine/pull/3853) | 0.84 | — | 3 | 4 files, +947/-249 |
| 22 | vLLM | 已合入 | [[HiSparse][Qwen4Exp] Support HiSparse with the NVFP4 QSA KV cache](https://github.com/vllm-project/vllm/pull/74707) | 0.83 | — | 5 | 5 files, +281/-64 |
| 23 | Megatron-LM | 已合入 | [Add source and Megatron weight dtype modes for HF export](https://github.com/NVIDIA/Megatron-LM/pull/10249) | 0.82 | 0.60 | 28 | 28 files, +1421/-106 |
| 24 | SGLang | 已合入 | [[Perf] [NVIDIA] qwen4: Port the SM120 single-request stack from the qwen4 branch](https://github.com/sgl-project/sglang/pull/58344) | 0.81 | 0.60 | 7 | 48 files, +6840/-54 |
| 25 | Megatron-LM | 已合入 | [Add tuned-table entries for the CSA output-RoPE reconstruction kernel](https://github.com/NVIDIA/Megatron-LM/pull/9714) | 0.80 | — | 8 | 4 files, +37/-4 |
| 26 | NIXL | 已合入 | [[MUSA]Feat:musa support prereq modifications of UCX backend](https://github.com/ai-dynamo/nixl/pull/2407) | 0.79 | 0.60 | 36 | 15 files, +352/-118 |
| 27 | SGLang | 已合入 | [[Perf] kda-replayssm: Commit a one-token verify in place](https://github.com/sgl-project/sglang/pull/50966) | 0.79 | 0.60 | 18 | 7 files, +323/-20 |
| 28 | SGLang | 已合入 | [[Perf] kernels: Vectorize CuTe DSL GDN decode kernel and support BF16/FP16 state pools](https://github.com/sgl-project/sglang/pull/52095) | 0.79 | 0.60 | 35 | 2 files, +643/-1345 |
| 29 | vLLM | 已合入 | [[Feature][DSv4.1] Enable PCP with Mooncake P/D on CUDA](https://github.com/vllm-project/vllm/pull/74478) | 0.78 | — | 6 |  |
| 30 | Mooncake | 已合入 | [[Perf][Store] Move decoded coro_rpc responses in Store RPC clients instead of deep-copying](https://github.com/kvcache-ai/Mooncake/pull/6481) | 0.78 | — | 9 |  |
| 31 | SGLang | 已合入 | [[Perf] trtllm_mha: Reuse the persistent multi-CTA KV counter in prefill](https://github.com/sgl-project/sglang/pull/58225) | 0.77 | — | 5 |  |
| 32 | SGLang | 新 PR | [[Feat] moe: Add Mooncake Elastic EP scale-down and fault polling support](https://github.com/sgl-project/sglang/pull/58644) | 0.77 | 0.80 | 19 |  |
| 33 | vLLM | 已合入 | [[Recipe] Ergo: add GB300 AgentX TP8/EP8 c1 and Dynamo PD presets](https://github.com/vllm-project/vllm/pull/74768) | 0.77 | — | 4 |  |
| 34 | vLLM | 已合入 | [[Perf][Quantization] Skip GPTQ MoE layout copies before Marlin repack](https://github.com/vllm-project/vllm/pull/68819) | 0.76 | — | 6 | 1 files, +13/-6 |
| 35 | SGLang | 已合入 | [[Perf] [AMD] kda: Fold the ReplaySSM checkpoint with a V-major tile on HIP](https://github.com/sgl-project/sglang/pull/56548) | 0.76 | — | 3 |  |
| 36 | SGLang | 已合入 | [[Feat] scheduler: Skip the unfinished chunked prefill for a pass while other requests are admitted](https://github.com/sgl-project/sglang/pull/57119) | 0.76 | — | 3 |  |
| 37 | vLLM | 已合入 | [[Perf][EPLB] Build the EPLB group's device communicator only for the pynccl EPLB communicator](https://github.com/vllm-project/vllm/pull/74259) | 0.76 | — | 7 | 1 files, +4/-0 |
| 38 | Megatron-LM | 新 PR | [feat(bridge): add xiaomi-mimo V2.6 Flash RL text model support](https://github.com/NVIDIA/Megatron-LM/pull/10729) | 0.76 | 0.80 | 14 |  |
| 39 | TransformerEngine | 新 PR | [[PyTorch][Common] Add flat-bucket Adam multi-tensor kernels](https://github.com/NVIDIA/TransformerEngine/pull/4116) | 0.76 | 0.80 | 5 |  |
| 40 | Mooncake | 已合入 | [[PG][4b/N] Add NCCL device route (LSA + GIN)](https://github.com/kvcache-ai/Mooncake/pull/5364) | 0.76 | — | 4 |  |
| 41 | vLLM | 已合入 | [[Perf][Qwen4Exp] Enable Blackwell FP8 QSA sparse attention and tune Split-K on SM121](https://github.com/vllm-project/vllm/pull/74416) | 0.76 | — | 3 |  |
| 42 | SGLang | 已合入 | [[Perf] [AMD] ergo: Fuse shared expert rmsnorm and routed output addition](https://github.com/sgl-project/sglang/pull/58633) | 0.75 | — | 2 |  |
| 43 | Mooncake | 已合入 | [[Perf][Store-RS] Optimize placement ranking and routed batch_put candidate staging](https://github.com/kvcache-ai/Mooncake/pull/6408) | 0.75 | — | 4 |  |
| 44 | Mooncake | 已合入 | [[Perf][Store-RS] Replace quadratic scratch planning and sort-based span coalescing](https://github.com/kvcache-ai/Mooncake/pull/6407) | 0.74 | — | 3 |  |
| 45 | TransformerEngine | 新 PR | [Add Philox stochastic rounding for 16-bit (BF16/FP16) parameters in FusedAdam](https://github.com/NVIDIA/TransformerEngine/pull/4118) | 0.73 | — | 6 |  |
| 46 | SGLang | 已合入 | [[Perf] [AMD] ergo: Fuse routed expert RMSNorm and weighted top-k sum](https://github.com/sgl-project/sglang/pull/58696) | 0.73 | — | 1 |  |
| 47 | Megatron-LM | 已合入 | [[Bridge] Export unclamped KV-cache scales and GGML / IQ weights through megatron.bridge](https://github.com/NVIDIA/Megatron-LM/pull/10512) | 0.73 | — | 14 |  |
| 48 | vLLM | 新 PR | [[ROCm][Sampler] Two-pass top-p route for small top-p batches on gfx950](https://github.com/vllm-project/vllm/pull/74752) | 0.73 | — | 8 |  |
| 49 | vLLM | 新 PR | [[XPU][EC] Enable host memory pinning on XPU](https://github.com/vllm-project/vllm/pull/74931) | 0.73 | — | 10 |  |
| 50 | Megatron-LM | 新 PR | [[recipes] Add Qwen3.5-35B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10735) | 0.73 | — | 12 |  |
| 51 | Megatron-LM | 新 PR | [[recipes] Add EXAONE 4.5 VL 33B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10736) | 0.73 | — | 12 |  |
| 52 | Mooncake | 新 PR | [[Store] Add durable weight upsert lifecycle and native RPCs](https://github.com/kvcache-ai/Mooncake/pull/6523) | 0.72 | — | 11 |  |
| 53 | Megatron-LM | 新 PR | [[recipes] Add Muse Spark Open and Nemotron-3/3.5 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10761) | 0.72 | — | 10 |  |
| 54 | vLLM | 新 PR | [[Perf][GDN] Lower the FlashInfer chunk-parallel prefill cutoff to 4096 for single-prefill steps](https://github.com/vllm-project/vllm/pull/74853) | 0.72 | — | 8 |  |
| 55 | SGLang | 新 PR | [[Perf] [AMD] dsa: Free decode memory for GLM-5.x DCP under PD](https://github.com/sgl-project/sglang/pull/58655) | 0.72 | — | 8 |  |
| 56 | SGLang | 新 PR | [[Perf] [NPU] MiniMax-H3: optimize MiniMax-H3 audio VAE decoding](https://github.com/sgl-project/sglang/pull/58724) | 0.72 | — | 8 |  |
| 57 | Megatron-LM | 新 PR | [Add preserve_rng_state() for disposable work that must not move training RNG](https://github.com/NVIDIA/Megatron-LM/pull/10727) | 0.71 | — | 8 |  |
| 58 | SGLang | 新 PR | [[Perf] [NVIDIA] minimax: Prefill index top-k through FlashInfer's fused indexer on SM107](https://github.com/sgl-project/sglang/pull/58550) | 0.71 | — | 7 |  |
| 59 | SGLang | 新 PR | [[Perf] [AMD] dsa: Add a 64-head FP8 sparse MLA prefill kernel for gfx950](https://github.com/sgl-project/sglang/pull/58703) | 0.71 | — | 7 |  |
| 60 | vLLM | 新 PR | [[Perf][Spec Decode] Skip unreachable dynamic draft decode CUDA graphs](https://github.com/vllm-project/vllm/pull/74881) | 0.71 | — | 6 |  |
| 61 | SGLang | 新 PR | [[Feat] diffusion: Add residency apply/commit/rollback and layerwise teardown](https://github.com/sgl-project/sglang/pull/58534) | 0.71 | — | 5 |  |
| 62 | SGLang | 新 PR | [[Feat] diffusion: Fill the residency warmup record with phases, layer uses and stage timings](https://github.com/sgl-project/sglang/pull/58536) | 0.71 | — | 5 |  |
| 63 | SGLang | 新 PR | [[Feat] multimodal: Enable router input_ids forwarding for GLM-4V / GLM-5.3-Flash image chats](https://github.com/sgl-project/sglang/pull/58801) | 0.71 | — | 5 |  |
| 64 | SGLang | 新 PR | [[Feat] disaggregation: Mark KV-transfer failure aborts with err_type KVTransferError](https://github.com/sgl-project/sglang/pull/58538) | 0.71 | — | 2 |  |
| 65 | SGLang | 新 PR | [[Perf] hunyuan_v4_flash: Share sliding-window indices and ragged offsets across layers](https://github.com/sgl-project/sglang/pull/58600) | 0.71 | — | 2 |  |
| 66 | Mooncake | 新 PR | [[Perf][EP] Right-size shared memory and enable SM90 PDL for elastic epilogues](https://github.com/kvcache-ai/Mooncake/pull/6534) | 0.71 | — | 9 |  |
| 67 | SGLang | 新 PR | [[Perf] [NVIDIA] layernorm: Route GLM-5.3-Flash mhc_pre to FlashInfer's SM103 kernel on GB300 at the token counts where it is faster](https://github.com/sgl-project/sglang/pull/58553) | 0.71 | — | 6 |  |
| 68 | PyTorch | 新 PR | [[XPU] Add a Triton grouped_mm template for max-autotune](https://github.com/pytorch/pytorch/pull/209843) | 0.70 | — | 5 |  |
| 69 | vLLM | 新 PR | [[Perf][Quantization] Resolve Humming linear forward arguments once](https://github.com/vllm-project/vllm/pull/74738) | 0.70 | — | 4 |  |
| 70 | vLLM | 新 PR | [[Recipe] Enable KV offloading for Inkling-2-Small](https://github.com/vllm-project/vllm/pull/74728) | 0.70 | — | 5 |  |
| 71 | vLLM | 新 PR | [[Model] Support auxiliary hidden states in Nemotron Shortcut](https://github.com/vllm-project/vllm/pull/74756) | 0.70 | — | 5 |  |
| 72 | SGLang | 已合入 | [[Perf] [AMD] muse-spark: Run the target QKV projection at 129-256 verify rows on hipBLASLt BF16](https://github.com/sgl-project/sglang/pull/56302) | 0.70 | — | 0 |  |
| 73 | SGLang | 已合入 | [[Feat] diffusion: Attribute warmup measurements to the running stage](https://github.com/sgl-project/sglang/pull/58171) | 0.70 | — | 0 |  |
| 74 | Megatron-LM | 新 PR | [[recipes] Add the Inkling 2 Small image-text SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10731) | 0.70 | 0.60 | 22 |  |
| 75 | SGLang | 新 PR | [[Perf] fp8: Enable block-wise FP8 GEMV and Triton Split-K/SWAP_AB on SM89](https://github.com/sgl-project/sglang/pull/58639) | 0.70 | — | 5 |  |
| 76 | SGLang | 新 PR | [[Perf] glm5_next: Use materialize_multimodal_features and defer pre-embed feature move](https://github.com/sgl-project/sglang/pull/58502) | 0.70 | 0.60 | 7 |  |
| 77 | Megatron-LM | 新 PR | [[recipes] Add GLM-5 and GLM-5.2 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10737) | 0.70 | — | 5 |  |
| 78 | vLLM | 新 PR | [[Core][Scheduler] Add opt-in aging to cache-aware admission](https://github.com/vllm-project/vllm/pull/74705) | 0.69 | — | 4 |  |
| 79 | vLLM | 新 PR | [[Perf][MRV2] Spec decode: one-kernel drafted/verified counts, no FP32 logits copy when processing in place](https://github.com/vllm-project/vllm/pull/74674) | 0.69 | — | 3 |  |
| 80 | Megatron-LM | 新 PR | [[recipes] Add Qwen3.5-VL native SFT and mock-data pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10760) | 0.69 | 0.60 | 16 |  |
| 81 | SGLang | 新 PR | [[Perf] [AMD] ergo: Add split-KV long-prefix append attention on gfx950](https://github.com/sgl-project/sglang/pull/58523) | 0.69 | — | 3 |  |
| 82 | SGLang | 新 PR | [[Perf] qsa: Bound graph row metadata page-table copies to active pages](https://github.com/sgl-project/sglang/pull/58711) | 0.69 | — | 1 |  |
| 83 | PyTorch | 新 PR | [[prims] Support PrivateUse1 backends in run_and_save_rng_state and run_with_rng_state](https://github.com/pytorch/pytorch/pull/209795) | 0.69 | — | 4 |  |
| 84 | TransformerEngine | 新 PR | [[Common][PyTorch] Optimize NVFP4 2D multi-tensor quantization and transpose kernels](https://github.com/NVIDIA/TransformerEngine/pull/4117) | 0.69 | — | 1 |  |
| 85 | Megatron-LM | 新 PR | [[recipes] Add Gemma 4 VL 26B-A4B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10732) | 0.69 | 0.60 | 13 |  |
| 86 | vLLM | 新 PR | [[Mamba][KV Connector] Support GDN ReplaySSM with NIXL P/D disaggregation](https://github.com/vllm-project/vllm/pull/74866) | 0.69 | — | 3 |  |
| 87 | vLLM | 新 PR | [[Perf][Determinism] Use 16x16 small tile for narrow FP32 matmul_persistent](https://github.com/vllm-project/vllm/pull/74879) | 0.69 | — | 3 |  |
| 88 | vLLM | 新 PR | [[Model] Support FP8 indexer in Nemotron Shortcut](https://github.com/vllm-project/vllm/pull/74891) | 0.69 | — | 3 |  |
| 89 | vLLM | 新 PR | [[ROCm] Add bf16 W4A16 prefill rescale-chain Triton kernel for gfx1151](https://github.com/vllm-project/vllm/pull/74897) | 0.69 | — | 3 |  |
| 90 | SGLang | 新 PR | [[Perf] [NVIDIA] qsa: Prefill indexer top-k through FlashInfer's fused kernel on SM107](https://github.com/sgl-project/sglang/pull/58551) | 0.68 | — | 3 |  |
| 91 | SGLang | 新 PR | [[Perf] [NVIDIA] quantization: Route small-M dense MXFP8 GEMMs on SM107 to FlashInfer's specialized kernel](https://github.com/sgl-project/sglang/pull/58552) | 0.68 | — | 3 |  |
| 92 | SGLang | 新 PR | [[Perf] [NVIDIA] moe: Add H20-3e Triton 3.8.0 MoE configs for Hy4-Flash (E=512, N=384)](https://github.com/sgl-project/sglang/pull/58614) | 0.68 | — | 3 |  |
| 93 | SGLang | 新 PR | [[Perf] qsa: Generalize grouped verify MQA decode to d in {2,3,4,8} and SM80-SM120](https://github.com/sgl-project/sglang/pull/58750) | 0.68 | — | 3 |  |
| 94 | TransformerEngine | 新 PR | [[Common] Support SM12x (consumer Blackwell) in CUTLASS MXFP4 x MXFP8 GEMM](https://github.com/NVIDIA/TransformerEngine/pull/4119) | 0.68 | — | 1 |  |
| 95 | PyTorch | 新 PR | [[dynamo] Add context-specific recompile hints](https://github.com/pytorch/pytorch/pull/209836) | 0.67 | — | 2 |  |
| 96 | PyTorch | 新 PR | [[dynamo] Add context-specific NumPy and callable recompile hints](https://github.com/pytorch/pytorch/pull/209838) | 0.67 | — | 2 |  |
| 97 | PyTorch | 新 PR | [[Dynamo] Add recompile hints for opaque and stateful objects](https://github.com/pytorch/pytorch/pull/209864) | 0.67 | — | 2 |  |
| 98 | PyTorch | 新 PR | [Add recompile hints for forward monkeypatching and closure guards clearly](https://github.com/pytorch/pytorch/pull/209886) | 0.67 | — | 2 |  |
| 99 | vLLM | 新 PR | [[Perf][Frontend] Cache repeated label tokenization for Liquid d1](https://github.com/vllm-project/vllm/pull/74760) | 0.67 | — | 2 |  |
| 100 | vLLM | 新 PR | [[ROCm][Perf] Add adaptive row-tiling Triton kernel for symmetric int4 GPTQ MoE on gfx12x](https://github.com/vllm-project/vllm/pull/74827) | 0.67 | — | 2 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 8400 tokens · 输出 2800 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-17`；强制重算：加 `--force`。
