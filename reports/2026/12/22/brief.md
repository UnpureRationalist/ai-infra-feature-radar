# 2026-12-22 · Infra Feature Radar

> 追踪窗口：2026-12-21 00:00 – 2026-12-22 00:00（Asia/Shanghai）
> 扫描 PR 850 条 / Release 0 个 · 筛出 feature 211 条 · 已合入/发布 57 条 · 新提案 154 条

## 已合入 / 新发布

### 1. [[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155)
`SGLang` · 已合入 · @mingfeima · 量化、推理/服务、Kernel/编译

**综合 0.94**（规则 0.94）

**摘要**：Optimize CPU MoE and quantized GEMM kernels on Intel Xeon AMX/AVX-512 across both small-M decode and large-M prefill:

1. MXFP4 compute throughput: Existing MXFP4_W4A16 unpacks weights to BF16 and runs on AMX-BF16, missi…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / 推理/服务；6 评论 / 1 reaction；改动：27 files, +4016/-2208；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/57155) · [Files changed](https://github.com/sgl-project/sglang/pull/57155/files)

### 2. [[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578)
`SGLang` · 已合入 · @yuchengliu1 · Kernel/编译、量化、模型/架构

**综合 0.93**（规则 0.93）

**摘要**：Enable CPU inference for the GLM4 family, including GLM-4.5 MoE and GLM4V / GLM4V-MoE, by filling the missing CPU quantization, routing, and vision tensor-parallel paths.

This is a fresh implementation branch based on t…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 量化；33 评论 / 0 reaction；改动：20 files, +1061/-171；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/48578) · [Files changed](https://github.com/sgl-project/sglang/pull/48578/files)

### 3. [[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819)
`vLLM` · 已合入 · @orozery · 分布式/通信、KV Cache/显存、RL/后训练

**综合 0.92**（规则 0.92）

**摘要**：The CPU offload worker needs a copy mechanism for rows that live on another node. The existing local engines address pinned host memory in this process;…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：分布式/通信 / KV Cache/显存；25 评论 / 0 reaction；改动：11 files, +2279/-13；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/72819) · [Files changed](https://github.com/vllm-project/vllm/pull/72819/files)

### 4. [[Feat] [SAIL] moe: Fuse SiLU-and-mul with per-token RNE INT8 quantization](https://github.com/sgl-project/sglang/pull/56951)
`SGLang` · 已合入 · @JackZeng0208 · 量化、Kernel/编译、模型/架构

**综合 0.91**（规则 0.91）

**摘要**：On SAIL, the DeepGEMM INT8 MoE path (TP and contiguous EP) currently runs SiLU-and-mul and per-token INT8 quantization as two separate kernels, writing and reading back an intermediate BF16 activation tensor on every MoE…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / Kernel/编译；11 评论 / 1 reaction；改动：10 files, +797/-43；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/56951) · [Files changed](https://github.com/sgl-project/sglang/pull/56951/files)

### 5. [[Store] Add opt-in client-side raw DEFLATE KV codec with QAT backend](https://github.com/kvcache-ai/Mooncake/pull/6029)
`Mooncake` · 已合入 · @yuanwu2017 · KV Cache/显存、分布式/通信、推理/服务

**综合 0.91**（规则 0.91）

**摘要**：Implements the client-side, lossless host-object codec from RFC #6022. KV cache reuse is the motivating use case; the codec itself accepts contiguous host bytes and requires no model layout.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：KV Cache/显存 / 分布式/通信；20 评论 / 2 reaction；改动：11 files, +1648/-0；项目优先级 0.88

[打开 GitHub](https://github.com/kvcache-ai/Mooncake/pull/6029) · [Files changed](https://github.com/kvcache-ai/Mooncake/pull/6029/files)

## 新提案 / 进行中

- **0.70** [[Perf] multimodal: Share NumPy image M-RoPE with token-space Qwen strategy](https://github.com/sgl-project/sglang/pull/60164) — SGLang · 新 PR — The token-space Qwen processor builds image M-RoPE positions with per-image PyTorch operations, concatenation and a full reduction. On long prompts these operations can engage the CPU thread pool on the tokenizer event l…
- **0.69** [[Perf] arm64: Pre-pack INT8 weights for the i8mm GEMM](https://github.com/sgl-project/sglang/pull/59943) — SGLang · 新 PR — Have found that on ARM64 W8A8 INT8 GEMM repack B matrix on every call. Main goal of this PR is to move that work to weight-loading time and adds kernels that consume the pre-packed layout directly.…
- **0.69** [[Perf] diffusion: Optimize LingBot-Video modulation kernel, RoPE caching, and offload prefetch](https://github.com/sgl-project/sglang/pull/60009) — SGLang · 新 PR — lingbot_video_moe_t2v has been running close to its CI latency budget on 1× H100. Profiling the model and stage timeline revealed three independent bottlenecks:

1.…
- **0.69** [[Perf] multimodal: Overlap token-space prompt tokenization with media loading](https://github.com/sgl-project/sglang/pull/60167) — SGLang · 新 PR — With --enable-token-space-processor, the tokenizer manager finishes encoding a raw generation prompt before image loading starts. For a single screenshot, these independent steps can run concurrently to reduce time to fi…
- **0.69** [[Perf] [NVIDIA] dsa: Reuse Prims-TS workspace across prepared batch sizes](https://github.com/sgl-project/sglang/pull/60029) — SGLang · 新 PR — PrimsTSSparseMLA keeps a separate scratch buffer for every decode batch size it warms up, even when one stream runs all the plans serially.…
- **0.69** [[Perf][KV Offload] Overlap preemption spills with model execution](https://github.com/vllm-project/vllm/pull/76091) — vLLM · 新 PR — With store_trigger="on_preemption" (#74021), the scheduler marks every preemption store job for immediate flushing. On the worker, handle_preemptions() uses the compute-stream fence from #71301, so — as noted in #71301's…
- **0.69** [[Linear][OOT] Support prepend and backend membership in register_linear_kernel](https://github.com/vllm-project/vllm/pull/76264) — vLLM · 新 PR — Out-of-tree platform plugins that share an existing PlatformEnum candidate bucket (for example, CUDA-compatible plugins declaring PlatformEnum.CUDA) cannot adopt register_linear_kernel() today without directly mutating p…
- **0.68** [[Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) — SGLang · 新 PR — This PR is part of the GLM-5.3-Flash Intel Xeon CPU enablement and optimization series ([4/N], following #54628, #54917, and #54950), adding optimized CPU kernels for Manifold-Constrained Hyper-Connections (mHC) covering…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | SGLang | 已合入 | [[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | 0.94 | — | 6 | 27 files, +4016/-2208 |
| 2 | SGLang | 已合入 | [[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578) | 0.93 | — | 33 | 20 files, +1061/-171 |
| 3 | vLLM | 已合入 | [[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819) | 0.92 | — | 25 | 11 files, +2279/-13 |
| 4 | SGLang | 已合入 | [[Feat] [SAIL] moe: Fuse SiLU-and-mul with per-token RNE INT8 quantization](https://github.com/sgl-project/sglang/pull/56951) | 0.91 | — | 11 | 10 files, +797/-43 |
| 5 | Mooncake | 已合入 | [[Store] Add opt-in client-side raw DEFLATE KV codec with QAT backend](https://github.com/kvcache-ai/Mooncake/pull/6029) | 0.91 | — | 20 | 11 files, +1648/-0 |
| 6 | vLLM | 已合入 | [[Model] Add Muse Glimmer 1.5 support](https://github.com/vllm-project/vllm/pull/75696) | 0.90 | — | 8 | 5 files, +721/-78 |
| 7 | SGLang | 已合入 | [[Feat] deepseek: Accept the DeepSeek API spelling of chat prefix completion](https://github.com/sgl-project/sglang/pull/59665) | 0.89 | — | 14 | 15 files, +312/-14 |
| 8 | SGLang | 已合入 | [[Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | 0.89 | — | 11 | 15 files, +521/-51 |
| 9 | SGLang | 已合入 | [[Perf] vision: Fuse NeoX ViT RoPE in Triton and cache invariant grid geometry](https://github.com/sgl-project/sglang/pull/59854) | 0.88 | — | 9 | 11 files, +1533/-229 |
| 10 | SGLang | 已合入 | [[Perf] dspark: Fuse RMSNorm+MXFP8 quantization and zero-copy commit-KV projection](https://github.com/sgl-project/sglang/pull/54707) | 0.88 | — | 12 | 11 files, +403/-31 |
| 11 | vLLM | 已合入 | [[ROCm][MiniMax-M3.1] Add core amd_kernels target routes for single-node TP4/TP1 serving](https://github.com/vllm-project/vllm/pull/75784) | 0.87 | — | 8 | 9 files, +1174/-35 |
| 12 | SGLang | 已合入 | [[Perf] [AMD] qsa: Share compressed-key reads across the four verify rows of a request on gfx950](https://github.com/sgl-project/sglang/pull/48625) | 0.86 | — | 28 | 3 files, +145/-44 |
| 13 | vLLM | 已合入 | [[XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch](https://github.com/vllm-project/vllm/pull/75111) | 0.86 | — | 16 | 4 files, +328/-0 |
| 14 | SGLang | 已合入 | [[Perf] diffusion/magi2preview: Pipeline the Ulysses exchange over head groups](https://github.com/sgl-project/sglang/pull/53705) | 0.85 | — | 12 | 6 files, +438/-35 |
| 15 | SGLang | 已合入 | [[Perf] multimodal: Split a deferred long Qwen3-VL video on a single GPU](https://github.com/sgl-project/sglang/pull/57319) | 0.85 | — | 22 | 2 files, +142/-11 |
| 16 | SGLang | 已合入 | [[Perf] engram: Read host-table rows from the checkpoint with preadv](https://github.com/sgl-project/sglang/pull/54412) | 0.85 | — | 18 | 2 files, +543/-2 |
| 17 | SGLang | 已合入 | [[Feat] tracing: Explain per-request prefill admission waits](https://github.com/sgl-project/sglang/pull/50539) | 0.85 | — | 15 | 4 files, +278/-3 |
| 18 | Mooncake | 已合入 | [[Conductor] Optimize HashStrategy codecs and HTTP /query hot path (1/2)](https://github.com/kvcache-ai/Mooncake/pull/6367) | 0.85 | — | 17 | 3 files, +605/-194 |
| 19 | SGLang | 已合入 | [[Feat] [NVIDIA] muse-spark: Expert relocation and a BF16 TRT-LLM expert window for out-of-tree kernels](https://github.com/sgl-project/sglang/pull/58270) | 0.84 | — | 12 | 4 files, +326/-6 |
| 20 | SGLang | 已合入 | [[Perf] [NVIDIA] muse-spark-open: Fuse all-gather + Norm + Quant](https://github.com/sgl-project/sglang/pull/47517) | 0.83 | — | 8 | 5 files, +468/-16 |
| 21 | vLLM | 已合入 | [[XPU][EC] Enable host memory pinning on XPU](https://github.com/vllm-project/vllm/pull/74931) | 0.83 | — | 10 | 6 files, +78/-29 |
| 22 | SGLang | 已合入 | [[Perf] DFlash: compute the draft KV ring's block locs inside the draft-block prepare](https://github.com/sgl-project/sglang/pull/58248) | 0.83 | — | 9 | 5 files, +210/-46 |
| 23 | SGLang | 已合入 | [[Feat] [Intel] GLM-5.3-Flash: [2/N] Support sigmoid activation in fused_rmsnorm_gated_cpu](https://github.com/sgl-project/sglang/pull/54917) | 0.82 | — | 7 | 5 files, +106/-23 |
| 24 | SGLang | 已合入 | [[Feat] [CPU] graph: Allow skipping Dynamo guard evaluation on graph replay](https://github.com/sgl-project/sglang/pull/52524) | 0.82 | — | 8 | 3 files, +401/-13 |
| 25 | SGLang | 已合入 | [[Feat] cuda-graph: Decline persistence SAVE when FlashInfer autotune cache reuse is off](https://github.com/sgl-project/sglang/pull/59126) | 0.82 | — | 9 | 3 files, +94/-2 |
| 26 | SGLang | 已合入 | [[Perf] [NVIDIA] fa4: Bound varlen split-KV combine by max query length](https://github.com/sgl-project/sglang/pull/53808) | 0.81 | — | 9 | 4 files, +65/-6 |
| 27 | SGLang | 已合入 | [[Perf] Scheduler: Retire out-of-window SWA rows when a prefill completes](https://github.com/sgl-project/sglang/pull/52714) | 0.81 | — | 4 | 2 files, +94/-0 |
| 28 | SGLang | 已合入 | [[Feat] server_args: Scope auto KV sizing parallelism allowlist per model](https://github.com/sgl-project/sglang/pull/59976) | 0.81 | — | 8 | 2 files, +77/-21 |
| 29 | SGLang | 已合入 | [[Feat] [CPU] Enable: Step-3.5-Flash and Step-3.7-Flash on xeon](https://github.com/sgl-project/sglang/pull/56379) | 0.81 | — | 15 | 3 files, +9/-1 |
| 30 | SGLang | 已合入 | [[Feat] diffusion/flux3: Keep PrimsTS autotune results in FlashInfer's managed store](https://github.com/sgl-project/sglang/pull/58856) | 0.79 | — | 10 | 1 files, +14/-10 |
| 31 | SGLang | 已合入 | [[Perf] diffusion/qwen-image: Keep single-row text prefill capturable](https://github.com/sgl-project/sglang/pull/59907) | 0.79 | — | 2 |  |
| 32 | vLLM | 已合入 | [[Benchmark] Extract shared random-token and latency-stat helpers](https://github.com/vllm-project/vllm/pull/73454) | 0.79 | — | 7 |  |
| 33 | SGLang | 已合入 | [[Feat] [CPU] DeepSeek-V4.1-Flash: [1/N] Add fused_sqrtsoftplus_topk_cpu kernel](https://github.com/sgl-project/sglang/pull/57200) | 0.78 | — | 7 |  |
| 34 | vLLM | 已合入 | [[Perf][GLM-5.3] Extend GLM low-latency BF16 GEMM table on SM103](https://github.com/vllm-project/vllm/pull/64504) | 0.78 | — | 6 |  |
| 35 | vLLM | 已合入 | [[Perf][GDN] Slice spec-prefix mixed batches to enable fused MTP decode](https://github.com/vllm-project/vllm/pull/71075) | 0.78 | — | 6 |  |
| 36 | vLLM | 已合入 | [[Perf][GDN] Use streaming stores (__stcs) for 16-bit fused MTP state writes](https://github.com/vllm-project/vllm/pull/76217) | 0.78 | — | 6 |  |
| 37 | SGLang | 已合入 | [[Perf] [NVIDIA] dsv41-flash: Speed up verification and MXFP4 serving on Hopper](https://github.com/sgl-project/sglang/pull/59930) | 0.78 | — | 5 |  |
| 38 | SGLang | 已合入 | [[Feat] mem_cache: Size the mamba state pool after capture with CUDA VMM](https://github.com/sgl-project/sglang/pull/59961) | 0.78 | — | 5 |  |
| 39 | SGLang | 已合入 | [[Perf] diffusion/magi2: Optimize the MAGI-2 Refiner on Hopper](https://github.com/sgl-project/sglang/pull/56061) | 0.78 | — | 6 |  |
| 40 | vLLM | 已合入 | [[HY4 Flash][EPLB] Support expert load balancing for HY4 Flash](https://github.com/vllm-project/vllm/pull/76153) | 0.77 | — | 5 |  |
| 41 | SGLang | 已合入 | [[Feat] unified_cache: Support Full+SWA MHA pools and post-capture VMM backing in MooncakeDirectLinker](https://github.com/sgl-project/sglang/pull/58933) | 0.77 | — | 4 |  |
| 42 | SGLang | 已合入 | [[Perf] cuda_graph: Add SkippableGraphNodes and preallocated DraftSamplerBuffers for verify graph folding](https://github.com/sgl-project/sglang/pull/59329) | 0.77 | — | 4 |  |
| 43 | Mooncake | 已合入 | [[Perf][TE] Gate RDMA worker cancellation scans with a monotonic cancel_epoch](https://github.com/kvcache-ai/Mooncake/pull/6628) | 0.77 | — | 6 |  |
| 44 | SGLang | 已合入 | [[Feat] qwen4_exp: Support --language-model-only](https://github.com/sgl-project/sglang/pull/51663) | 0.76 | — | 4 |  |
| 45 | SGLang | 已合入 | [[Perf] multimodal: Cut VLM pre-forward host latency across token expansion, feature hashing, and IPC/VMM lease recycling](https://github.com/sgl-project/sglang/pull/59853) | 0.76 | — | 3 |  |
| 46 | SGLang | 已合入 | [[Perf] diffusion: Enable MiniMax-H3 online AdaLN by default with safety guards](https://github.com/sgl-project/sglang/pull/59951) | 0.76 | — | 3 |  |
| 47 | vLLM | 已合入 | [[Perf] Add SM90 skinny GEMM plans for Muse Glimmer](https://github.com/vllm-project/vllm/pull/75675) | 0.76 | — | 3 |  |
| 48 | SGLang | 已合入 | [[Feat] [CPU] DeepSeek-V4.1-Flash: [2/N] Add interleaved apply_rotary_emb_cpu kernel](https://github.com/sgl-project/sglang/pull/57213) | 0.75 | — | 3 |  |
| 49 | SGLang | 已合入 | [[Perf] diffusion/wan: Tile the bias add for large NVFP4 projections on SM103](https://github.com/sgl-project/sglang/pull/59229) | 0.75 | — | 2 |  |
| 50 | SGLang | 已合入 | [[Perf] diffusion/flux2: Share RoPE loads across packed Q and K heads on SM103](https://github.com/sgl-project/sglang/pull/59376) | 0.75 | — | 2 |  |
| 51 | SGLang | 已合入 | [[Perf] diffusion/anima: Use a BF16 lookup kernel for large erf GELU inputs on SM103](https://github.com/sgl-project/sglang/pull/59403) | 0.75 | — | 2 |  |
| 52 | SGLang | 已合入 | [[Perf] diffusion: Fuse online FP8/MXFP8 QKV weights in Wan2.2 and harden MXFP8 bias/ignored_layers](https://github.com/sgl-project/sglang/pull/59828) | 0.75 | — | 2 |  |
| 53 | SGLang | 已合入 | [[Perf] diffusion/sensenova: Write paired CFG projections directly into the output](https://github.com/sgl-project/sglang/pull/59895) | 0.75 | — | 2 |  |
| 54 | SGLang | 已合入 | [[Perf] diffusion: Batch Cosmos3 text CFG across unequal prompt lengths](https://github.com/sgl-project/sglang/pull/60005) | 0.75 | — | 2 |  |
| 55 | vLLM | 已合入 | [[RL][AuxOutput] Add single-pass multi-field reader read_aux_fields(_batch)](https://github.com/vllm-project/vllm/pull/75410) | 0.74 | — | 2 |  |
| 56 | vLLM | 已合入 | [[Perf][Model] Reduce Muse Glimmer vision peak VRAM by 3.7 GiB via F.rms_norm](https://github.com/vllm-project/vllm/pull/76099) | 0.74 | — | 2 |  |
| 57 | verl | 已合入 | [[fsdp, worker] feat: delegate HF weight export to FSDPTurbo.export_hf_weights](https://github.com/verl-project/verl/pull/9126) | 0.71 | — | 1 |  |
| 58 | SGLang | 新 PR | [[Perf] multimodal: Share NumPy image M-RoPE with token-space Qwen strategy](https://github.com/sgl-project/sglang/pull/60164) | 0.70 | — | 4 |  |
| 59 | SGLang | 新 PR | [[Perf] arm64: Pre-pack INT8 weights for the i8mm GEMM](https://github.com/sgl-project/sglang/pull/59943) | 0.69 | — | 4 |  |
| 60 | SGLang | 新 PR | [[Perf] diffusion: Optimize LingBot-Video modulation kernel, RoPE caching, and offload prefetch](https://github.com/sgl-project/sglang/pull/60009) | 0.69 | — | 3 |  |
| 61 | SGLang | 新 PR | [[Perf] multimodal: Overlap token-space prompt tokenization with media loading](https://github.com/sgl-project/sglang/pull/60167) | 0.69 | — | 3 |  |
| 62 | SGLang | 新 PR | [[Perf] [NVIDIA] dsa: Reuse Prims-TS workspace across prepared batch sizes](https://github.com/sgl-project/sglang/pull/60029) | 0.69 | — | 1 |  |
| 63 | vLLM | 新 PR | [[Perf][KV Offload] Overlap preemption spills with model execution](https://github.com/vllm-project/vllm/pull/76091) | 0.69 | — | 3 |  |
| 64 | vLLM | 新 PR | [[Linear][OOT] Support prepend and backend membership in register_linear_kernel](https://github.com/vllm-project/vllm/pull/76264) | 0.69 | — | 3 |  |
| 65 | SGLang | 新 PR | [[Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) | 0.68 | — | 2 |  |
| 66 | SGLang | 新 PR | [[Feat] [Intel] GLM-5.3-Flash: [5/N] Support KDA prefill and optimize GDN/KDA on CPU](https://github.com/sgl-project/sglang/pull/60096) | 0.68 | — | 2 |  |
| 67 | Mooncake | 新 PR | [[Perf][Store-RS] Use bounded backoff for transfer completion polling](https://github.com/kvcache-ai/Mooncake/pull/6699) | 0.68 | — | 4 |  |
| 68 | SGLang | 新 PR | [[Perf] pp/spec: Eliminate per-step CPU seq_lens syncs and use async D2H for relayed accept](https://github.com/sgl-project/sglang/pull/60000) | 0.67 | — | 2 |  |
| 69 | SGLang | 新 PR | [[Perf] [AMD] dsv4: Fused MegaMoE router front and shared expert inside MegaMoE for DEP8 on gfx950](https://github.com/sgl-project/sglang/pull/60068) | 0.67 | — | 2 |  |
| 70 | SGLang | 新 PR | [[Perf] [AMD] dsv4: gfx950 attention-block fast paths and tuned wqkv_a / o_proj GEMMs](https://github.com/sgl-project/sglang/pull/60069) | 0.67 | — | 2 |  |
| 71 | SGLang | 新 PR | [[Perf] [NVIDIA] gdn: Add SM90 low-rank W=4 Tensor Core Triton kernel for read-only / ReplaySSM verify](https://github.com/sgl-project/sglang/pull/60074) | 0.67 | — | 2 |  |
| 72 | SGLang | 新 PR | [[Feat] [Intel] muse_glimmer: Enable Muse-Glimmer-1.5-30B-INT4 on Intel Xeon and BMG](https://github.com/sgl-project/sglang/pull/60105) | 0.67 | — | 2 |  |
| 73 | SGLang | 新 PR | [[Feat] [AMD] mega_moe: MegaMoE on gfx942 via aiter MegaMoE Gfx942 Fp8 for Qwen3 / Qwen3.5 / Qwen3-Next](https://github.com/sgl-project/sglang/pull/60211) | 0.67 | — | 2 |  |
| 74 | verl | 新 PR | [[trainer, reward] feat: filter prompt groups after external reward failures](https://github.com/verl-project/verl/pull/9389) | 0.67 | — | 3 |  |
| 75 | PyTorch | 新 PR | [Add deterministic CUDA backward for linear1d interpolation](https://github.com/pytorch/pytorch/pull/210572) | 0.67 | — | 2 |  |
| 76 | vLLM | 新 PR | [[Rust Frontend] Add embeddings to text and API layers](https://github.com/vllm-project/vllm/pull/76142) | 0.66 | — | 1 |  |
| 77 | NIXL | 新 PR | [[Draft] feat(gpu): Add UCX PUT context submission](https://github.com/ai-dynamo/nixl/pull/2993) | 0.66 | — | 3 |  |
| 78 | NIXL | 新 PR | [gpunetio: Add port_num and opt-in gid_index=auto RoCE v2 discovery](https://github.com/ai-dynamo/nixl/pull/3013) | 0.66 | — | 3 |  |
| 79 | SGLang | 新 PR | [[Perf] hicache: Trim host-only Full KV leaves by page shortfall in place](https://github.com/sgl-project/sglang/pull/60103) | 0.66 | — | 1 |  |
| 80 | SGLang | 新 PR | [[Perf] [CPU] cpu-kernels: Unify fast FP8-to-BF16 conversion and optimize exact LUT path](https://github.com/sgl-project/sglang/pull/60220) | 0.66 | — | 1 |  |
| 81 | PyTorch | 新 PR | [[Windows][CPU] Enable AVX2 and AVX512 SIMD horizontal reductions on MSVC](https://github.com/pytorch/pytorch/pull/210567) | 0.66 | — | 1 |  |
| 82 | PyTorch | 新 PR | [[xpu] Support allocator config per_process_memory_fraction on XPU](https://github.com/pytorch/pytorch/pull/210580) | 0.66 | — | 1 |  |
| 83 | vLLM | 新 PR | [[ROCm][Inkling2] Enable Inkling2-Small on gfx1250](https://github.com/vllm-project/vllm/pull/76071) | 0.66 | — | 1 |  |
| 84 | vLLM | 新 PR | [[Perf][Core] Skip all-idle DP dummy batches and pipeline async dummy execution](https://github.com/vllm-project/vllm/pull/76088) | 0.66 | — | 1 |  |
| 85 | vLLM | 新 PR | [[Perf][KV Connector] Batch HF3FS gather and scatter](https://github.com/vllm-project/vllm/pull/76301) | 0.66 | — | 1 |  |
| 86 | vLLM | 新 PR | [[Feature]Expert-wise MoE offloading on NVLink-C2C coherent systems (GH200 / GB200) with NUMA-placed expert tensors](https://github.com/vllm-project/vllm/pull/76444) | 0.66 | — | 1 |  |
| 87 | SGLang | 新 PR | [[Perf] [XPU] attention: Fuse page metadata updates for full prefill graphs](https://github.com/sgl-project/sglang/pull/60013) | 0.65 | — | 1 |  |
| 88 | SGLang | 新 PR | [[Perf] [NVIDIA] moe: Add H100 Triton MoE config for DeepSeek-V2-Lite (E=64, N=1408)](https://github.com/sgl-project/sglang/pull/60028) | 0.65 | — | 1 |  |
| 89 | SGLang | 新 PR | [[Perf] pd: Enable async EAGLE draft D2H on PP local-result prefill path](https://github.com/sgl-project/sglang/pull/60032) | 0.65 | — | 1 |  |
| 90 | SGLang | 新 PR | [[Feat] [NVIDIA] kernel_plugins/nvidia: Expose CustomAllReduceV2 lamport and push-workspace views through MegakernelBinding](https://github.com/sgl-project/sglang/pull/60095) | 0.65 | — | 1 |  |
| 91 | SGLang | 新 PR | [[Perf] disaggregation: Reuse KV transfer ranges and submit large Mooncake batches as arrays](https://github.com/sgl-project/sglang/pull/60098) | 0.65 | — | 1 |  |
| 92 | SGLang | 新 PR | [[Perf] attention: Fuse GDN output reduction with zigzag CP sharding](https://github.com/sgl-project/sglang/pull/60181) | 0.65 | — | 1 |  |
| 93 | SGLang | 新 PR | [[Perf] multimodal: Enable frame-group video encoding for Qwen3.5 and Qwen3-VL-MoE](https://github.com/sgl-project/sglang/pull/60219) | 0.65 | — | 1 |  |
| 94 | SGLang | 新 PR | [[Perf] [AMD] dsa: Optimize gfx950 DCP8 decode (bmm96, gated dcp_a2a, merged q_b+wq_b)](https://github.com/sgl-project/sglang/pull/60241) | 0.65 | — | 1 |  |
| 95 | verl | 新 PR | [[trainer, cfg] feat: support custom rollout sample logging in V1 PPO](https://github.com/verl-project/verl/pull/9401) | 0.64 | — | 1 |  |
| 96 | verl | 新 PR | [[rollout, hardware] feat: add a CANN backend for MXFP8 weight export on Ascend](https://github.com/verl-project/verl/pull/9402) | 0.64 | — | 1 |  |
| 97 | verl | 新 PR | [[rollout, trainer, cfg] feat: allow a separate context budget for V1 single-turn validation](https://github.com/verl-project/verl/pull/9405) | 0.64 | — | 1 |  |
| 98 | verl | 新 PR | [[fsdp, worker, cfg] feat: reuse actor weights for reference engine](https://github.com/verl-project/verl/pull/9406) | 0.64 | — | 1 |  |
| 99 | NIXL | 新 PR | [NIXLBENCH: Make the etcd message poll interval configurable](https://github.com/ai-dynamo/nixl/pull/3006) | 0.63 | — | 10 |  |
| 100 | Megatron-LM | 新 PR | [perf(wide-residual): port shortcut fusion to Rubin (sm_107) and optimize replay/read tiling](https://github.com/NVIDIA/Megatron-LM/pull/10919) | 0.63 | — | 5 |  |

---

规则分由 Feature 信号、PR 阶段、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：0 次调用 · 输入 0 tokens · 输出 0 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-22`；强制重算：加 `--force`。
