# 2026-12-22 · Infra Feature Radar

> 追踪窗口：2026-12-21 00:00 – 2026-12-22 00:00（Asia/Shanghai）
> 扫描 PR 846 条 / Release 0 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 210 条追踪候选 · 已落地/发布 58 条 · 新提案 152 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 0 · PR 3

### 值得看的 PR

- **0.68** [feat(kvcache): support NVIDIA GPUDirect RDMA in the native SDK](https://github.com/deepseek-ai/3FS/pull/509) — 3FS · 为 3FS 原生 KVCache SDK 增加 NVIDIA GPUDirect RDMA 支持，存储节点可直接在 GPU 显存与存储之间传输 KV block，无需经客户端主机内存中转。
- **0.59** [Add Extra User Metadata and Improve Cache Directory Hierarchy](https://github.com/deepseek-ai/DeepJIT/pull/61) — DeepJIT · 为 DeepJIT 增加额外的用户元数据，并改进缓存目录的层级结构。
- **0.54** [Allow retrying failed eval dataset conversions at the same output path](https://github.com/deepseek-ai/DeepSpec/pull/101) — DeepSpec · 允许在 eval 数据集转换失败后于同一输出路径重试：转换出错时关闭流、校验路径仍指向自建文件并尝试删除，避免残留部分行或空文件导致 FileExistsError。

## 已落地 / 新发布

### 1. [[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155)
`SGLang` · 已合入 · @mingfeima · 量化、推理/服务、Kernel/编译

**综合 0.89**（规则 0.94 / LLM 0.80）

> CPU 推理的 MoE 与量化 GEMM 是 Xeon 部署的关键瓶颈，该改动直接提升 decode/prefill 路径的吞吐与内存效率。

**摘要**：为 SGLang CPU 后端新增 MXFP4 W4A8 INT8 快速路径，并优化 Intel Xeon AMX/AVX-512 上的 MoE 与量化 GEMM kernel，减少临时缓冲区分配和缓存低效问题。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / 推理/服务；6 评论 / 1 reaction；改动：27 files, +4016/-2208；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/57155) · [Files changed](https://github.com/sgl-project/sglang/pull/57155/files)

### 2. [[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578)
`SGLang` · 已合入 · @yuchengliu1 · Kernel/编译、量化、模型/架构

**综合 0.89**（规则 0.93 / LLM 0.80）

> 扩展了 CPU 推理对主流 MoE 与多模态模型的支持，对无 GPU 或 CPU 部署场景的模型覆盖很重要。

**摘要**：为 SGLang 启用 GLM4 系列（含 GLM-4.5 MoE、GLM4V/GLM4V-MoE）的 CPU 推理，补齐 CPU 量化、路由和视觉张量并行路径，并新增 per-channel FP8 权重缩放与 W8A16 FP8 线性/MoE 执行。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 量化；33 评论 / 0 reaction；改动：20 files, +1061/-171；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/48578) · [Files changed](https://github.com/sgl-project/sglang/pull/48578/files)

### 3. [[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819)
`vLLM` · 已合入 · @orozery · 分布式/通信、KV Cache/显存、RL/后训练

**综合 0.88**（规则 0.92 / LLM 0.80）

> 跨节点 KV cache 卸载是长上下文与分布式推理的关键基础设施，预构建 descriptor 可避免每次传输重建开销。

**摘要**：为 vLLM KV Offload 新增基于 NIXL 的多 peer 拷贝引擎，通过预构建 descriptor 列表、单边 posting 与显式完成/中止处理实现跨节点 KV 行传输。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：分布式/通信 / KV Cache/显存；25 评论 / 0 reaction；改动：11 files, +2279/-13；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/72819) · [Files changed](https://github.com/vllm-project/vllm/pull/72819/files)

### 4. [[XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch](https://github.com/vllm-project/vllm/pull/75111)
`vLLM` · 已合入 · @zufangzhu · 量化、训练系统、Kernel/编译

**综合 0.86**（规则 0.86）

**摘要**：Add TorchInt4W4A16LinearKernel for Intel XPU so that --linear-backend=torch dispatches INT4 weight-only (W4A16) mixed-precision linear layers to PyTorch's native torch._weight_int4pack_mm_with_scales_and_zeros (backed by…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：量化 / 训练系统；16 评论 / 0 reaction；改动：4 files, +328/-0；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/75111) · [Files changed](https://github.com/vllm-project/vllm/pull/75111/files)

### 5. [[Perf] diffusion/magi2preview: Pipeline the Ulysses exchange over head groups](https://github.com/sgl-project/sglang/pull/53705)
`SGLang` · 已合入 · @pandalee99 · Kernel/编译、模型/架构、KV Cache/显存

**综合 0.85**（规则 0.85）

**摘要**：Magi2SinkAttention drives FlashAttentionImpl.forward_varlen directly, because that is the only path that accepts the per-head sink logits and the sliding window the model needs.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 模型/架构；12 评论 / 0 reaction；改动：6 files, +438/-35；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/53705) · [Files changed](https://github.com/sgl-project/sglang/pull/53705/files)

## 新提案 / 进行中

- **0.74** [[Perf][KV Offload] Overlap preemption spills with model execution](https://github.com/vllm-project/vllm/pull/76091) — vLLM · 新 PR — 针对 store_trigger="on_preemption" 的 KV offload，将抢占时的 spill 与模型执行重叠，避免单个立即复用的 block 导致 model.forward() 等待整个 spill 完成。
- **0.73** [[Perf] arm64: Pre-pack INT8 weights for the i8mm GEMM](https://github.com/sgl-project/sglang/pull/59943) — SGLang · 新 PR — 为 ARM64 W8A8 INT8 GEMM 新增权重预打包路径：在权重加载时完成 B 矩阵重排，并提供直接消费预打包布局的 i8mm_matmul_packed_b kernel，通过 SGLANG_CPU_ARM64_INT8_PREPACK=1 选择性开启。
- **0.73** [[Feat] [XPU] fp8: Quantize online FP8 linear weights while loading](https://github.com/sgl-project/sglang/pull/59989) — SGLang · 新 PR — 为 SGLang 的 XPU 后端新增 XPUOnlineFp8LinearMethod，在加载 BF16 checkpoint 时对 dense linear 权重在线量化为 FP8，避免先以 BF16 分配全部权重导致显存不足。
- **0.69** [[Perf] diffusion: Optimize LingBot-Video modulation kernel, RoPE caching, and offload prefetch](https://github.com/sgl-project/sglang/pull/60009) — SGLang · 新 PR — lingbot_video_moe_t2v has been running close to its CI latency budget on 1× H100. Profiling the model and stage timeline revealed three independent bottlenecks:

1.…
- **0.69** [[Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) — SGLang · 新 PR — This PR is part of the GLM-5.3-Flash Intel Xeon CPU enablement and optimization series ([4/N], following #54628, #54917, and #54950), adding optimized CPU kernels for Manifold-Constrained Hyper-Connections (mHC) covering…
- **0.69** [[Perf] multimodal: Overlap token-space prompt tokenization with media loading](https://github.com/sgl-project/sglang/pull/60167) — SGLang · 新 PR — With --enable-token-space-processor, the tokenizer manager finishes encoding a raw generation prompt before image loading starts. For a single screenshot, these independent steps can run concurrently to reduce time to fi…
- **0.69** [[Perf] [NVIDIA] dsa: Reuse Prims-TS workspace across prepared batch sizes](https://github.com/sgl-project/sglang/pull/60029) — SGLang · 新 PR — PrimsTSSparseMLA keeps a separate scratch buffer for every decode batch size it warms up, even when one stream runs all the plans serially.…
- **0.69** [[inductor] lowerings accept SymInts args for tensor add/sub](https://github.com/pytorch/pytorch/pull/210486) — PyTorch · 新 PR — Linked issue or supporting maintainer

Supported by @jansel
Summary (human written only)
phase 0, part2: make lowerings accept symints args for tensors temporarily

torch.add(a, b, alpha=a.shape[0] * 2) flows as:

Note t…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | SGLang | 已合入 | [[Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | 0.89 | 0.80 | 6 | 27 files, +4016/-2208 |
| 2 | SGLang | 已合入 | [[Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578) | 0.89 | 0.80 | 33 | 20 files, +1061/-171 |
| 3 | vLLM | 已合入 | [[KV Offload] Add a prepped multi-peer NIXL copy engine](https://github.com/vllm-project/vllm/pull/72819) | 0.88 | 0.80 | 25 | 11 files, +2279/-13 |
| 4 | vLLM | 已合入 | [[XPU][Kernel] Add TorchInt4W4A16LinearKernel for --linear-backend=torch](https://github.com/vllm-project/vllm/pull/75111) | 0.86 | — | 16 | 4 files, +328/-0 |
| 5 | SGLang | 已合入 | [[Perf] diffusion/magi2preview: Pipeline the Ulysses exchange over head groups](https://github.com/sgl-project/sglang/pull/53705) | 0.85 | — | 12 | 6 files, +438/-35 |
| 6 | SGLang | 已合入 | [[Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | 0.85 | 0.80 | 11 | 15 files, +521/-51 |
| 7 | SGLang | 已合入 | [[Perf] multimodal: Split a deferred long Qwen3-VL video on a single GPU](https://github.com/sgl-project/sglang/pull/57319) | 0.85 | — | 22 | 2 files, +142/-11 |
| 8 | SGLang | 已合入 | [[Perf] vision: Fuse NeoX ViT RoPE in Triton and cache invariant grid geometry](https://github.com/sgl-project/sglang/pull/59854) | 0.85 | 0.80 | 9 | 11 files, +1533/-229 |
| 9 | SGLang | 已合入 | [[Perf] engram: Read host-table rows from the checkpoint with preadv](https://github.com/sgl-project/sglang/pull/54412) | 0.85 | — | 18 | 2 files, +543/-2 |
| 10 | SGLang | 已合入 | [[Perf] dspark: Fuse RMSNorm+MXFP8 quantization and zero-copy commit-KV projection](https://github.com/sgl-project/sglang/pull/54707) | 0.85 | 0.80 | 12 | 11 files, +403/-31 |
| 11 | SGLang | 已合入 | [[Feat] tracing: Explain per-request prefill admission waits](https://github.com/sgl-project/sglang/pull/50539) | 0.85 | — | 15 | 4 files, +278/-3 |
| 12 | vLLM | 已合入 | [[ROCm][MiniMax-M3.1] Add core amd_kernels target routes for single-node TP4/TP1 serving](https://github.com/vllm-project/vllm/pull/75784) | 0.85 | 0.80 | 8 | 9 files, +1174/-35 |
| 13 | Mooncake | 已合入 | [[Conductor] Optimize HashStrategy codecs and HTTP /query hot path (1/2)](https://github.com/kvcache-ai/Mooncake/pull/6367) | 0.85 | — | 17 | 3 files, +605/-194 |
| 14 | SGLang | 已合入 | [[Feat] [NVIDIA] muse-spark: Expert relocation and a BF16 TRT-LLM expert window for out-of-tree kernels](https://github.com/sgl-project/sglang/pull/58270) | 0.84 | — | 12 | 4 files, +326/-6 |
| 15 | SGLang | 已合入 | [[Perf] [NVIDIA] muse-spark-open: Fuse all-gather + Norm + Quant](https://github.com/sgl-project/sglang/pull/47517) | 0.83 | — | 8 | 5 files, +468/-16 |
| 16 | vLLM | 已合入 | [[XPU][EC] Enable host memory pinning on XPU](https://github.com/vllm-project/vllm/pull/74931) | 0.83 | — | 10 | 6 files, +78/-29 |
| 17 | SGLang | 已合入 | [[Perf] DFlash: compute the draft KV ring's block locs inside the draft-block prepare](https://github.com/sgl-project/sglang/pull/58248) | 0.83 | — | 9 | 5 files, +210/-46 |
| 18 | SGLang | 已合入 | [[Feat] [Intel] GLM-5.3-Flash: [2/N] Support sigmoid activation in fused_rmsnorm_gated_cpu](https://github.com/sgl-project/sglang/pull/54917) | 0.82 | — | 7 | 5 files, +106/-23 |
| 19 | SGLang | 已合入 | [[Feat] [CPU] graph: Allow skipping Dynamo guard evaluation on graph replay](https://github.com/sgl-project/sglang/pull/52524) | 0.82 | — | 8 | 3 files, +401/-13 |
| 20 | SGLang | 已合入 | [[Feat] cuda-graph: Decline persistence SAVE when FlashInfer autotune cache reuse is off](https://github.com/sgl-project/sglang/pull/59126) | 0.82 | — | 9 | 3 files, +94/-2 |
| 21 | SGLang | 已合入 | [[Perf] Scheduler: Retire out-of-window SWA rows when a prefill completes](https://github.com/sgl-project/sglang/pull/52714) | 0.82 | — | 5 | 2 files, +94/-0 |
| 22 | SGLang | 已合入 | [[Perf] [NVIDIA] fa4: Bound varlen split-KV combine by max query length](https://github.com/sgl-project/sglang/pull/53808) | 0.81 | — | 9 | 4 files, +65/-6 |
| 23 | SGLang | 已合入 | [[Feat] server_args: Scope auto KV sizing parallelism allowlist per model](https://github.com/sgl-project/sglang/pull/59976) | 0.81 | — | 8 | 2 files, +77/-21 |
| 24 | SGLang | 已合入 | [[Feat] [CPU] Enable: Step-3.5-Flash and Step-3.7-Flash on xeon](https://github.com/sgl-project/sglang/pull/56379) | 0.81 | — | 15 | 3 files, +9/-1 |
| 25 | SGLang | 已合入 | [[Feat] [SAIL] moe: Fuse SiLU-and-mul with per-token RNE INT8 quantization](https://github.com/sgl-project/sglang/pull/56951) | 0.80 | 0.60 | 11 | 10 files, +797/-43 |
| 26 | Mooncake | 已合入 | [[Store] Add opt-in client-side raw DEFLATE KV codec with QAT backend](https://github.com/kvcache-ai/Mooncake/pull/6029) | 0.80 | 0.60 | 20 | 11 files, +1648/-0 |
| 27 | vLLM | 已合入 | [[Model] Add Muse Glimmer 1.5 support](https://github.com/vllm-project/vllm/pull/75696) | 0.79 | 0.60 | 8 | 5 files, +721/-78 |
| 28 | SGLang | 已合入 | [[Feat] diffusion/flux3: Keep PrimsTS autotune results in FlashInfer's managed store](https://github.com/sgl-project/sglang/pull/58856) | 0.79 | — | 10 | 1 files, +14/-10 |
| 29 | SGLang | 已合入 | [[Feat] deepseek: Accept the DeepSeek API spelling of chat prefix completion](https://github.com/sgl-project/sglang/pull/59665) | 0.79 | 0.60 | 14 | 15 files, +312/-14 |
| 30 | SGLang | 已合入 | [[Perf] diffusion/qwen-image: Keep single-row text prefill capturable](https://github.com/sgl-project/sglang/pull/59907) | 0.79 | — | 2 |  |
| 31 | vLLM | 已合入 | [[Benchmark] Extract shared random-token and latency-stat helpers](https://github.com/vllm-project/vllm/pull/73454) | 0.79 | — | 7 |  |
| 32 | SGLang | 已合入 | [[Feat] [CPU] DeepSeek-V4.1-Flash: [1/N] Add fused_sqrtsoftplus_topk_cpu kernel](https://github.com/sgl-project/sglang/pull/57200) | 0.78 | — | 7 |  |
| 33 | vLLM | 已合入 | [[Perf][GLM-5.3] Extend GLM low-latency BF16 GEMM table on SM103](https://github.com/vllm-project/vllm/pull/64504) | 0.78 | — | 6 |  |
| 34 | vLLM | 已合入 | [[Perf][GDN] Slice spec-prefix mixed batches to enable fused MTP decode](https://github.com/vllm-project/vllm/pull/71075) | 0.78 | — | 6 |  |
| 35 | vLLM | 已合入 | [[Perf][GDN] Use streaming stores (__stcs) for 16-bit fused MTP state writes](https://github.com/vllm-project/vllm/pull/76217) | 0.78 | — | 6 |  |
| 36 | SGLang | 已合入 | [[Perf] [NVIDIA] dsv41-flash: Speed up verification and MXFP4 serving on Hopper](https://github.com/sgl-project/sglang/pull/59930) | 0.78 | — | 5 |  |
| 37 | SGLang | 已合入 | [[Feat] mem_cache: Size the mamba state pool after capture with CUDA VMM](https://github.com/sgl-project/sglang/pull/59961) | 0.78 | — | 5 |  |
| 38 | SGLang | 已合入 | [[Perf] diffusion/magi2: Optimize the MAGI-2 Refiner on Hopper](https://github.com/sgl-project/sglang/pull/56061) | 0.78 | — | 6 |  |
| 39 | vLLM | 已合入 | [[HY4 Flash][EPLB] Support expert load balancing for HY4 Flash](https://github.com/vllm-project/vllm/pull/76153) | 0.77 | — | 5 |  |
| 40 | SGLang | 已合入 | [[Perf] [AMD] qsa: Share compressed-key reads across the four verify rows of a request on gfx950](https://github.com/sgl-project/sglang/pull/48625) | 0.77 | 0.60 | 28 | 3 files, +145/-44 |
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
| 57 | vLLM | 新 PR | [[Perf][KV Offload] Overlap preemption spills with model execution](https://github.com/vllm-project/vllm/pull/76091) | 0.74 | 0.80 | 6 |  |
| 58 | SGLang | 新 PR | [[Perf] arm64: Pre-pack INT8 weights for the i8mm GEMM](https://github.com/sgl-project/sglang/pull/59943) | 0.73 | 0.80 | 4 |  |
| 59 | SGLang | 新 PR | [[Feat] [XPU] fp8: Quantize online FP8 linear weights while loading](https://github.com/sgl-project/sglang/pull/59989) | 0.73 | 0.80 | 4 |  |
| 60 | verl | 已合入 | [[fsdp, worker] feat: delegate HF weight export to FSDPTurbo.export_hf_weights](https://github.com/verl-project/verl/pull/9126) | 0.71 | — | 1 |  |
| 61 | SGLang | 新 PR | [[Perf] diffusion: Optimize LingBot-Video modulation kernel, RoPE caching, and offload prefetch](https://github.com/sgl-project/sglang/pull/60009) | 0.69 | — | 3 |  |
| 62 | SGLang | 新 PR | [[Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) | 0.69 | — | 3 |  |
| 63 | SGLang | 新 PR | [[Perf] multimodal: Overlap token-space prompt tokenization with media loading](https://github.com/sgl-project/sglang/pull/60167) | 0.69 | — | 3 |  |
| 64 | SGLang | 新 PR | [[Perf] [NVIDIA] dsa: Reuse Prims-TS workspace across prepared batch sizes](https://github.com/sgl-project/sglang/pull/60029) | 0.69 | — | 1 |  |
| 65 | PyTorch | 新 PR | [[inductor] lowerings accept SymInts args for tensor add/sub](https://github.com/pytorch/pytorch/pull/210486) | 0.69 | — | 3 |  |
| 66 | vLLM | 新 PR | [[Linear][OOT] Support prepend and backend membership in register_linear_kernel](https://github.com/vllm-project/vllm/pull/76264) | 0.69 | — | 3 |  |
| 67 | SGLang | 新 PR | [[Perf] [NVIDIA] gdn: Add SM90 low-rank W=4 Tensor Core Triton kernel for read-only / ReplaySSM verify](https://github.com/sgl-project/sglang/pull/60074) | 0.68 | — | 3 |  |
| 68 | SGLang | 新 PR | [[Perf] [AMD] dsa: Optimize gfx950 DCP8 decode (merged q_b+wq_b, mla_v_absorb)](https://github.com/sgl-project/sglang/pull/60241) | 0.68 | — | 3 |  |
| 69 | vLLM | 新 PR | [[Rust Frontend] Add embeddings to text and API layers](https://github.com/vllm-project/vllm/pull/76142) | 0.68 | — | 2 |  |
| 70 | vLLM | 新 PR | [[Quantization][Humming] Support QuantizedActivation fusion for Humming linears and Qwen3.5 norms](https://github.com/vllm-project/vllm/pull/76110) | 0.68 | 0.60 | 9 |  |
| 71 | DeepSeek | 新 PR | [feat(kvcache): support NVIDIA GPUDirect RDMA in the native SDK](https://github.com/deepseek-ai/3FS/pull/509) | 0.68 | 0.80 | 0 |  |
| 72 | SGLang | 新 PR | [[Perf] [CPU] cpu-kernels: Unify fast FP8-to-BF16 conversion and optimize exact LUT path](https://github.com/sgl-project/sglang/pull/60220) | 0.68 | — | 2 |  |
| 73 | Mooncake | 新 PR | [[Perf][Store-RS] Use bounded backoff for transfer completion polling](https://github.com/kvcache-ai/Mooncake/pull/6699) | 0.68 | — | 4 |  |
| 74 | SGLang | 新 PR | [[Feat] [Intel] muse_glimmer: Enable Muse-Glimmer-1.5-30B (BF16/INT4) on Intel Xeon and BMG](https://github.com/sgl-project/sglang/pull/60105) | 0.67 | 0.60 | 7 |  |
| 75 | vLLM | 新 PR | [[Feature]Expert-wise MoE offloading on NVLink-C2C coherent systems (GH200 / GB200) with NUMA-placed expert tensors](https://github.com/vllm-project/vllm/pull/76444) | 0.67 | — | 2 |  |
| 76 | SGLang | 新 PR | [[Perf] pp/spec: Eliminate per-step CPU seq_lens syncs and use async D2H for relayed accept](https://github.com/sgl-project/sglang/pull/60000) | 0.67 | — | 2 |  |
| 77 | SGLang | 新 PR | [[Perf] [AMD] dsv4: Fused MegaMoE router front and shared expert inside MegaMoE for DEP8 on gfx950](https://github.com/sgl-project/sglang/pull/60068) | 0.67 | — | 2 |  |
| 78 | SGLang | 新 PR | [[Perf] [AMD] dsv4: gfx950 attention-block fast paths and tuned wqkv_a / o_proj GEMMs](https://github.com/sgl-project/sglang/pull/60069) | 0.67 | — | 2 |  |
| 79 | SGLang | 新 PR | [[Perf] [NPU] moe: Use MXFP8 DeepEP low-latency dispatch dtype on Ascend 950](https://github.com/sgl-project/sglang/pull/60200) | 0.67 | — | 2 |  |
| 80 | SGLang | 新 PR | [[Perf] [NPU] kernels: Add state-contiguous KDA decode tile orientation for Ascend 950](https://github.com/sgl-project/sglang/pull/60202) | 0.67 | — | 2 |  |
| 81 | SGLang | 新 PR | [[Perf] [NPU] glm5: Overlap NoPE-MLA prep with DSA indexer on alt stream on Ascend 950](https://github.com/sgl-project/sglang/pull/60204) | 0.67 | — | 2 |  |
| 82 | SGLang | 新 PR | [[Feat] [AMD] mega_moe: MegaMoE on gfx942 via aiter MegaMoE Gfx942 Fp8 for Qwen3 / Qwen3.5 / Qwen3-Next](https://github.com/sgl-project/sglang/pull/60211) | 0.67 | — | 2 |  |
| 83 | SGLang | 新 PR | [[Perf] multimodal: Enable frame-group video encoding for Qwen3.5 and Qwen3-VL-MoE](https://github.com/sgl-project/sglang/pull/60219) | 0.67 | — | 2 |  |
| 84 | verl | 新 PR | [[trainer, reward] feat: filter prompt groups after external reward failures](https://github.com/verl-project/verl/pull/9389) | 0.67 | — | 3 |  |
| 85 | vLLM | 新 PR | [[Perf][Kernel] LUT-B SM107: relinquish the TMEM allocation permit right after alloc](https://github.com/vllm-project/vllm/pull/76255) | 0.67 | 0.60 | 5 |  |
| 86 | SGLang | 新 PR | [[Feat] [Intel] GLM-5.3-Flash: [5/N] Support KDA prefill and optimize GDN/KDA on CPU](https://github.com/sgl-project/sglang/pull/60096) | 0.67 | 0.60 | 4 |  |
| 87 | Megatron-LM | 新 PR | [perf(fusions): vectorize grad scaling, zero counting, and mixed-dtype GTP wgrad adds](https://github.com/NVIDIA/Megatron-LM/pull/10920) | 0.67 | — | 14 |  |
| 88 | PyTorch | 新 PR | [Add deterministic CUDA backward for linear1d interpolation](https://github.com/pytorch/pytorch/pull/210572) | 0.67 | — | 2 |  |
| 89 | NIXL | 新 PR | [feat(gpu): Add UCX PUT context submission](https://github.com/ai-dynamo/nixl/pull/2993) | 0.66 | — | 3 |  |
| 90 | NIXL | 新 PR | [gpunetio: Add port_num and opt-in gid_index=auto RoCE v2 discovery](https://github.com/ai-dynamo/nixl/pull/3013) | 0.66 | — | 3 |  |
| 91 | SGLang | 新 PR | [[Perf] hicache: Trim host-only Full KV leaves by page shortfall in place](https://github.com/sgl-project/sglang/pull/60103) | 0.66 | — | 1 |  |
| 92 | PyTorch | 新 PR | [[Windows][CPU] Enable AVX2 and AVX512 SIMD horizontal reductions on MSVC](https://github.com/pytorch/pytorch/pull/210567) | 0.66 | — | 1 |  |
| 93 | PyTorch | 新 PR | [[xpu] Support allocator config per_process_memory_fraction on XPU](https://github.com/pytorch/pytorch/pull/210580) | 0.66 | — | 1 |  |
| 94 | vLLM | 新 PR | [[Model] Enable EPLB for Mistral 5 with MTP](https://github.com/vllm-project/vllm/pull/76062) | 0.66 | — | 1 |  |
| 95 | vLLM | 新 PR | [[ROCm][Inkling2] Enable Inkling2-Small on gfx1250](https://github.com/vllm-project/vllm/pull/76071) | 0.66 | — | 1 |  |
| 96 | vLLM | 新 PR | [[Perf][Core] Skip all-idle DP dummy batches and pipeline async dummy execution](https://github.com/vllm-project/vllm/pull/76088) | 0.66 | — | 1 |  |
| 97 | vLLM | 新 PR | [[Perf][Frontend][MM] Use bounded CPU thread budget for online multimodal preprocessing](https://github.com/vllm-project/vllm/pull/76160) | 0.66 | — | 1 |  |
| 98 | vLLM | 新 PR | [[Perf][GDN] Lazily materialize Triton conv1d metadata and precompute FlashInfer prefill indices](https://github.com/vllm-project/vllm/pull/76259) | 0.66 | — | 1 |  |
| 99 | vLLM | 新 PR | [[Perf][KV Connector] Batch HF3FS gather and scatter](https://github.com/vllm-project/vllm/pull/76301) | 0.66 | — | 1 |  |
| 100 | SGLang | 新 PR | [[Perf] llava: Support ViT CUDA graph for the CLIP vision tower](https://github.com/sgl-project/sglang/pull/59962) | 0.65 | — | 1 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：2 次调用 · 输入 3165 tokens · 输出 1070 tokens · 缓存命中 13 次。

自检：`python -m infra_radar digest --day 2026-12-22`；强制重算：加 `--force`。
