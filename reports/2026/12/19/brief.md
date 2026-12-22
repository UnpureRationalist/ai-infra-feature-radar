# 2026-12-19 · Infra Feature Radar

> 追踪窗口：2026-12-18 00:00 – 2026-12-19 00:00（Asia/Shanghai）
> 扫描 PR 944 条 / Release 2 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 197 条追踪候选 · 已落地/发布 52 条 · 新提案 145 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 0 · PR 1

### 值得看的 PR

- **0.61** [feat(urma): distribute Jetties across two planes and support READ](https://github.com/deepseek-ai/DeepGEMM-Ascend/pull/62) — DeepGEMM-Ascend · DeepGEMM-Ascend 的 URMA 后端支持将 Jetties 按带宽权重分配到双平面并支持 READ，同时增加双平面缓冲区注册、端口与队列布局交换及初始化就绪检查。

## 已落地 / 新发布

### 1. [[Core] Add --kv-cache-host-pinned: host-pinned KV cache on integrated GPUs (GB10, Thor)](https://github.com/vllm-project/vllm/pull/60843)
`vLLM` · 已合入 · @aijanai · 推理/服务、分布式/通信、KV Cache/显存

**综合 0.88**（规则 0.92 / LLM 0.80）

> 解决集成 GPU 无法注册零拷贝 RDMA 缓冲的问题，直接影响 PD 分离场景下 prefill→decode 的 KV 传输路径与延迟。

**摘要**：新增 --kv-cache-host-pinned 选项，在 GB10/Thor 等集成（统一内存）GPU 上用 cudaHostRegister 注册主机内存作为 KV cache，使 NIXL connector 可注册 RDMA 并零拷贝传输。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / 分布式/通信；32 评论 / 0 reaction；改动：15 files, +551/-3；项目优先级 1.00

[打开 GitHub](https://github.com/vllm-project/vllm/pull/60843) · [Files changed](https://github.com/vllm-project/vllm/pull/60843/files)

### 2. [[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299)
`SGLang` · 已合入 · @shyeh25 · 推理/服务、Kernel/编译、分布式/通信

**综合 0.86**（规则 0.89 / LLM 0.80）

> 支持非对称 TP 的 PD 分离部署，避免默认开启的 DFlash draft KV ring 导致启动失败并减少小粒度传输开销。

**摘要**：在 Mooncake PD 分离且 prefill TP 小于 decode TP 时，将 SWA 与 DFlash draft-ring 的 head slice 在 prefill GPU 上聚合到注册 scratch 后批量传输，修复 draft KV ring 注册失败问题。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务 / Kernel/编译；15 评论 / 0 reaction；改动：11 files, +1415/-56；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/58299) · [Files changed](https://github.com/sgl-project/sglang/pull/58299/files)

### 3. [[Perf] [SM107] model/ergo: Add persistent experts and split-K GEMM table](https://github.com/sgl-project/sglang/pull/57731)
`SGLang` · 已合入 · @JustinTong0323 · Kernel/编译、分布式/通信、推理/服务

**综合 0.86**（规则 0.86）

**摘要**：> Note — SM107 hardware verification pending. Only upstream CPU unit tests and static checks have been verified so far; SM107 JIT compilation, CUDA kernel execution, and e2e serving / accuracy verification are pending SM…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / 分布式/通信；6 评论 / 0 reaction；改动：6 files, +2892/-10；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/57731) · [Files changed](https://github.com/sgl-project/sglang/pull/57731/files)

### 4. [feat(store): add gather read service for owner-push GET](https://github.com/kvcache-ai/Mooncake/pull/6428)
`Mooncake` · 已合入 · @voidxb · 分布式/通信、RL/后训练

**综合 0.86**（规则 0.86）

**摘要**：Introduce GatherReadService / GatherReadClient: a store-owned RPC service (coro_rpc, separate endpoint) that turns a set of source ranges into an owner-initiated RDMA WRITE into the caller's registered destination.…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：分布式/通信 / RL/后训练；11 评论 / 0 reaction；改动：5 files, +1544/-167；项目优先级 0.88

[打开 GitHub](https://github.com/kvcache-ai/Mooncake/pull/6428) · [Files changed](https://github.com/kvcache-ai/Mooncake/pull/6428/files)

### 5. [[Feat] rust-server: Process a request's multimodal input without a /generate](https://github.com/sgl-project/sglang/pull/58887)
`SGLang` · 已合入 · @metamergebot · KV Cache/显存、推理/服务、RL/后训练

**综合 0.86**（规则 0.86）

**摘要**：Stacked on #58880 (the Rust frontend's generic async MM offload and ingress context); this PR's own diff is its top commit.

An embedder of the Rust frontend (sglang-server) that needs a request's media run through the m…

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：KV Cache/显存 / 推理/服务；4 评论 / 0 reaction；改动：20 files, +566/-84；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/58887) · [Files changed](https://github.com/sgl-project/sglang/pull/58887/files)

## 新提案 / 进行中

- **0.78** [[Perf] DSA: shard TRT-LLM sparse prefill queries across attention ranks for Mistral Large 4](https://github.com/sgl-project/sglang/pull/59285) — SGLang · 新 PR — 为 Mistral Large 4 的 TRT-LLM sparse prefill 增加按 attention rank 分片 query 的路径，通过 Prims-TS 交换 heads 并在本地执行稀疏注意力后回传输出，同时保留 decode、投机解码、CUDA graph、DCP 和 prefill CP 的原有路径。
- **0.76** [[Perf][Quantization] Prefer b12x over CUTLASS for MXFP8 linears on SM12x](https://github.com/vllm-project/vllm/pull/75384) — vLLM · 新 PR — 在 SM12x 上调整 MXFP8 线性层内核优先级，使 decode 行数场景优先使用 b12x 而非 CUTLASS，并给出不同形状下的 GEMM 延迟对比。
- **0.76** [[SM120][DeepSeek-V4.1] Enable V4.1 inline MXFP8 and NVFP4 KV cache layouts](https://github.com/vllm-project/vllm/pull/75464) — vLLM · 新 PR — 在 CUDA SM120 上为 DeepSeek-V4.1 启用 inline MXFP8 与 NVFP4 KV cache 布局，接入 FlashInfer 的 SM120 DSv4.1 inline-scale sparse MLA 内核，并新增纯 Python 能力探测。
- **0.75** [[Feat] dense-dwdp: Support block-FP8 projections, generic family registry, and DeepSeek MLA/shared experts](https://github.com/sgl-project/sglang/pull/59401) — SGLang · 新 PR — 扩展 dense DWDP 支持 block-FP8 投影、通用模型家族注册表以及 DeepSeek MLA 和 shared experts，解除此前仅限 Kimi-K3 未量化实现的限制。
- **0.75** [runtime: Implement the NIXL operations agent for compressed transfers](https://github.com/ai-dynamo/nixl/pull/2977) — NIXL · 新 PR — NIXL 实现了 nixlOperationsAgent 接口，使应用可通过现有 nixlAgent 在 C++ 或 Python 中把带可选压缩/解压的 READ 或 WRITE 作为单个异步请求提交。
- **0.72** [[Performance][Kernel] Add SM120 generic M-bucket fallback for batch-invariant BF16 matmul](https://github.com/vllm-project/vllm/pull/75531) — vLLM · 新 PR — On SM120 (RTX PRO 6000 Blackwell, RTX 50 series), batch invariance (BI) routes unquantized BF16 linear layers to the persistent Triton matmul in vllm/model_executor/determinism/batch_invariant.py.…
- **0.72** [[Feat] nemotron_shortcut: Support Mistral Large 5 (NemoChonk) params.json, score-space routing, and MXFP8/MXFP4 loading](https://github.com/sgl-project/sglang/pull/59277) — SGLang · 新 PR — Add Day-0 model support for Mistral Large 5 / NemoChonk checkpoints (e.g. mistralai/NemoChonk-Nano-95B-A7B-Preview, 95.2B total / 6.7B active, 1M context, Pixtral vision) by extending SGLang's existing nemotron_shortcut…
- **0.72** [Add the Amazon Ergo 1.0 conversion bridge](https://github.com/NVIDIA/Megatron-LM/pull/10836) — Megatron-LM · 新 PR — What does this PR do?

Adds megatron.bridge support for importing the Amazon Ergo 1.0 checkpoint from Hugging Face and exporting it with its original tensor names and dtypes.…

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | vLLM | 已合入 | [[Core] Add --kv-cache-host-pinned: host-pinned KV cache on integrated GPUs (GB10, Thor)](https://github.com/vllm-project/vllm/pull/60843) | 0.88 | 0.80 | 32 | 15 files, +551/-3 |
| 2 | SGLang | 已合入 | [[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299) | 0.86 | 0.80 | 15 | 11 files, +1415/-56 |
| 3 | SGLang | 已合入 | [[Perf] [SM107] model/ergo: Add persistent experts and split-K GEMM table](https://github.com/sgl-project/sglang/pull/57731) | 0.86 | — | 6 | 6 files, +2892/-10 |
| 4 | Mooncake | 已合入 | [feat(store): add gather read service for owner-push GET](https://github.com/kvcache-ai/Mooncake/pull/6428) | 0.86 | — | 11 | 5 files, +1544/-167 |
| 5 | SGLang | 已合入 | [[Feat] rust-server: Process a request's multimodal input without a /generate](https://github.com/sgl-project/sglang/pull/58887) | 0.86 | — | 4 | 20 files, +566/-84 |
| 6 | SGLang | 已合入 | [[Perf] spec: presize the EAGLE post-verify graph pool for the largest batch](https://github.com/sgl-project/sglang/pull/51067) | 0.85 | — | 16 | 2 files, +418/-10 |
| 7 | SGLang | 已合入 | [[Perf] dspark: Split dense top-p accept sampling across the DP-TP group](https://github.com/sgl-project/sglang/pull/56010) | 0.85 | 0.80 | 15 | 9 files, +638/-106 |
| 8 | vLLM | 已合入 | [[Attention] Support FP8 queries for sparse MLA prefill](https://github.com/vllm-project/vllm/pull/72447) | 0.85 | 0.80 | 12 | 14 files, +308/-123 |
| 9 | SGLang | 已合入 | [[Feat] step5: Add Vision Encoder support for Step5ForConditionalGeneration](https://github.com/sgl-project/sglang/pull/59162) | 0.85 | — | 7 | 10 files, +262/-39 |
| 10 | vLLM | 已合入 | [[Kernel][Perf] Add H20 block-FP8 fused MoE config for E=512,N=128 (Qwen3.5-397B-A17B-FP8 TP8, up to 2.0x)](https://github.com/vllm-project/vllm/pull/62148) | 0.85 | — | 32 | 1 files, +147/-0 |
| 11 | SGLang | 已合入 | [[Feat] rust-server: Async multimodal offload, ingress context and status-carrying media/abort errors](https://github.com/sgl-project/sglang/pull/58880) | 0.85 | 0.80 | 4 | 25 files, +2207/-166 |
| 12 | SGLang | 已合入 | [[Perf] [AMD] qwen3.5: Fuse self-attn prepare on gfx950 (norm+RoPE+gate)](https://github.com/sgl-project/sglang/pull/45529) | 0.85 | — | 54 | 2 files, +65/-2 |
| 13 | SGLang | 已合入 | [[Feat] hicache: Trace L3 token reuse at prefill admission](https://github.com/sgl-project/sglang/pull/54682) | 0.85 | — | 9 | 3 files, +73/-1 |
| 14 | SGLang | 已合入 | [[Feat] [NPU] moe: Add eager Paged Experts support on Ascend](https://github.com/sgl-project/sglang/pull/51878) | 0.84 | — | 18 | 4 files, +90/-3 |
| 15 | vLLM | 已合入 | [[XPU] Enable HiSparse on XPU](https://github.com/vllm-project/vllm/pull/68941) | 0.84 | — | 11 | 7 files, +98/-19 |
| 16 | vLLM | 已合入 | [[Perf][Quantization] Resolve Humming linear forward arguments once](https://github.com/vllm-project/vllm/pull/74738) | 0.83 | — | 4 | 11 files, +100/-182 |
| 17 | Mooncake | 已合入 | [[Perf][EP] Right-size shared memory and enable SM90 PDL for elastic epilogues](https://github.com/kvcache-ai/Mooncake/pull/6534) | 0.83 | — | 9 | 8 files, +288/-44 |
| 18 | SGLang | 已合入 | [[Feat] disaggregation: Report prefill bootstrap requests that decode has reserved KV for](https://github.com/sgl-project/sglang/pull/58949) | 0.83 | — | 4 | 12 files, +213/-16 |
| 19 | SGLang | 已合入 | [[Perf] [NVIDIA] moe: Speed up Qwen3-30B-A3B and Qwen3.6-35B-A3B FP8 decode on H100 by 4%](https://github.com/sgl-project/sglang/pull/57302) | 0.82 | — | 6 | 4 files, +425/-6 |
| 20 | vLLM | 已合入 | [[RL][AuxOutput] Add vocab-parallel top-k logprobs object delivery (return_topk_logprobs)](https://github.com/vllm-project/vllm/pull/75289) | 0.81 | — | 4 | 5 files, +537/-41 |
| 21 | vLLM | 已合入 | [[XPU][Quantization] Support QuantizedActivation in XPUMxFp8LinearKernel](https://github.com/vllm-project/vllm/pull/75209) | 0.80 | — | 11 | 2 files, +24/-4 |
| 22 | vLLM | 已合入 | [[Rust Frontend] Add pooling support to engine core client and LLM](https://github.com/vllm-project/vllm/pull/74549) | 0.80 | 0.60 | 9 | 27 files, +1498/-58 |
| 23 | SGLang | 已合入 | [[Perf] [NVIDIA] minimax-m3: SM90 FP8-KV sparse prefill attention, dense paths](https://github.com/sgl-project/sglang/pull/55236) | 0.79 | 0.60 | 21 | 4 files, +985/-225 |
| 24 | SGLang | 已合入 | [[Perf] [NVIDIA] deepseek_ocr: Fuse the SAM global-block relative-position attention](https://github.com/sgl-project/sglang/pull/56176) | 0.79 | 0.60 | 11 | 6 files, +419/-2 |
| 25 | Megatron-LM | 已合入 | [[Bridge] Allow CP > 1 on Gemma 4 dense models through TE attention](https://github.com/NVIDIA/Megatron-LM/pull/10504) | 0.79 | 0.60 | 26 | 6 files, +568/-30 |
| 26 | vLLM | 已合入 | [[Perf][Spec Decode] Skip unreachable dynamic draft decode CUDA graphs](https://github.com/vllm-project/vllm/pull/74881) | 0.78 | — | 6 | 2 files, +26/-11 |
| 27 | SGLang | 已合入 | [[Feat] nemotron_shortcut: Support the breakable prefill CUDA graph](https://github.com/sgl-project/sglang/pull/58105) | 0.78 | — | 5 | 2 files, +81/-4 |
| 28 | SGLang | 已合入 | [[Feat] [Intel] GLM-5.3-Flash: [1/N] Support KDA decode and target verify on CPU](https://github.com/sgl-project/sglang/pull/54628) | 0.78 | 0.60 | 10 | 7 files, +1309/-224 |
| 29 | SGLang | 新 PR | [[Perf] DSA: shard TRT-LLM sparse prefill queries across attention ranks for Mistral Large 4](https://github.com/sgl-project/sglang/pull/59285) | 0.78 | 0.80 | 24 |  |
| 30 | SGLang | 已合入 | [[Perf] mm: Tokenize the GLM-V image prompt while the images are prepared](https://github.com/sgl-project/sglang/pull/57905) | 0.78 | 0.60 | 28 | 3 files, +279/-18 |
| 31 | vLLM | 已合入 | [[Perf][Qwen 3.5][XPU]  MXFP8 AG+GEMM for residual SP](https://github.com/vllm-project/vllm/pull/74115) | 0.77 | 0.60 | 31 | 2 files, +248/-0 |
| 32 | vLLM | 已合入 | [[Recipe][ROCm] Ergo MI355X AgentX: add the one-hour InferenceX results of #5737](https://github.com/vllm-project/vllm/pull/75374) | 0.77 | — | 3 |  |
| 33 | verl | 已合入 | [[ckpt, hardware] feat: unified ShardedP2PCheckpointEngine over pluggable P2PEngine](https://github.com/verl-project/verl/pull/9140) | 0.76 | — | 2 |  |
| 34 | SGLang | 已合入 | [[Feat] model/ergo: Support Hopper (SM90) MXFP4 Marlin W4A16 and DP attention all-reduce EP](https://github.com/sgl-project/sglang/pull/58158) | 0.76 | — | 3 |  |
| 35 | vLLM | 新 PR | [[Perf][Quantization] Prefer b12x over CUTLASS for MXFP8 linears on SM12x](https://github.com/vllm-project/vllm/pull/75384) | 0.76 | 0.80 | 11 |  |
| 36 | vLLM | 新 PR | [[SM120][DeepSeek-V4.1] Enable V4.1 inline MXFP8 and NVFP4 KV cache layouts](https://github.com/vllm-project/vllm/pull/75464) | 0.76 | 0.80 | 4 |  |
| 37 | SGLang | 新 PR | [[Feat] dense-dwdp: Support block-FP8 projections, generic family registry, and DeepSeek MLA/shared experts](https://github.com/sgl-project/sglang/pull/59401) | 0.75 | 0.80 | 10 |  |
| 38 | NIXL | 新 PR | [runtime: Implement the NIXL operations agent for compressed transfers](https://github.com/ai-dynamo/nixl/pull/2977) | 0.75 | 0.80 | 15 |  |
| 39 | SGLang | 已合入 | [[Feat] lora: [sglang-miles] Qwen4: expose LoRA modules and hidden dims](https://github.com/sgl-project/sglang/pull/56429) | 0.75 | — | 2 |  |
| 40 | SGLang | 已合入 | [[Feat] step5: Support fp8_e4m3 KV cache for Step5 sparse attention](https://github.com/sgl-project/sglang/pull/59163) | 0.75 | — | 2 |  |
| 41 | Megatron-LM | Release | [NVIDIA Megatron Core 0.21.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0) | 0.74 | — | 0 |  |
| 42 | PyTorch | Release | [PyTorch 2.16.0 Release](https://github.com/pytorch/pytorch/releases/tag/v2.16.0) | 0.74 | — | 0 |  |
| 43 | vLLM | 已合入 | [[Perf][Frontend] Cache repeated label tokenization for Liquid d1](https://github.com/vllm-project/vllm/pull/74760) | 0.74 | — | 2 |  |
| 44 | SGLang | 已合入 | [[Feat] model: [sglang-miles] Serve Qwen4 checkpoints on the Qwen4-Exp model](https://github.com/sgl-project/sglang/pull/55220) | 0.73 | — | 1 |  |
| 45 | vLLM | 新 PR | [[Performance][Kernel] Add SM120 generic M-bucket fallback for batch-invariant BF16 matmul](https://github.com/vllm-project/vllm/pull/75531) | 0.72 | — | 8 |  |
| 46 | NIXL | 已合入 | [[SSD Pooling]: Introduce the NIXL SSD Pooling runtime directory](https://github.com/ai-dynamo/nixl/pull/2969) | 0.72 | — | 2 |  |
| 47 | SGLang | 新 PR | [[Feat] nemotron_shortcut: Support Mistral Large 5 (NemoChonk) params.json, score-space routing, and MXFP8/MXFP4 loading](https://github.com/sgl-project/sglang/pull/59277) | 0.72 | — | 3 |  |
| 48 | Megatron-LM | 新 PR | [Add the Amazon Ergo 1.0 conversion bridge](https://github.com/NVIDIA/Megatron-LM/pull/10836) | 0.72 | — | 9 |  |
| 49 | SGLang | 新 PR | [[Perf] dsa: Reuse compiled CuTe paged MQA logits across workers](https://github.com/sgl-project/sglang/pull/59383) | 0.71 | — | 7 |  |
| 50 | Mooncake | 新 PR | [[Perf][TENT] Index registered buffers so findBuffer does not scan every MR](https://github.com/kvcache-ai/Mooncake/pull/6625) | 0.71 | — | 9 |  |
| 51 | verl | 新 PR | [[fsdp, rollout, model] feat: support Qwen4-35B-A3B GRPO with FSDP-Turbo on Ascend](https://github.com/verl-project/verl/pull/9338) | 0.71 | — | 9 |  |
| 52 | PyTorch | 新 PR | [[ROCm] Enable paged split-KV and num_splits in CK varlen FA2 on ROCm](https://github.com/pytorch/pytorch/pull/210147) | 0.70 | — | 2 |  |
| 53 | SGLang | 新 PR | [[Perf] diffusion: Reduce eager dispatch, Triton launch and Anima LoRA overhead](https://github.com/sgl-project/sglang/pull/59183) | 0.70 | — | 4 |  |
| 54 | SGLang | 新 PR | [[Perf] cuda_graph: Add SkippableGraphNodes and preallocated DraftSamplerBuffers for verify graph folding](https://github.com/sgl-project/sglang/pull/59329) | 0.70 | — | 4 |  |
| 55 | Mooncake | 新 PR | [[Perf][TE] Gate RDMA worker cancellation scans with a monotonic cancel_epoch](https://github.com/kvcache-ai/Mooncake/pull/6628) | 0.70 | — | 6 |  |
| 56 | SGLang | 已合入 | [[Perf] pp: Size non-first-stage prefill graph proxy buffers to per-rank rows](https://github.com/sgl-project/sglang/pull/58879) | 0.70 | — | 0 |  |
| 57 | SGLang | 已合入 | [[Feat] spec: Keep decode rounds without draft proposals out of the draft acceptance statistics](https://github.com/sgl-project/sglang/pull/58884) | 0.70 | — | 0 |  |
| 58 | SGLang | 已合入 | [[Perf] mem_cache: Pack unified-memory ends on the device around rows a network transfer still holds](https://github.com/sgl-project/sglang/pull/58889) | 0.70 | — | 0 |  |
| 59 | SGLang | 已合入 | [[Perf] mem_cache: Back up and restore a retracted request's unified KV without a host sync](https://github.com/sgl-project/sglang/pull/58896) | 0.70 | — | 0 |  |
| 60 | SGLang | 已合入 | [[Perf] multimodal: Cap the parallel BLAKE3 digest at 4 threads above 2 MiB](https://github.com/sgl-project/sglang/pull/58961) | 0.70 | — | 0 |  |
| 61 | SGLang | 已合入 | [[Perf] pd: Queue a last KV send's host index copies before its forward launches](https://github.com/sgl-project/sglang/pull/58966) | 0.70 | — | 0 |  |
| 62 | SGLang | 已合入 | [[Perf] multimodal: Skip the encoder-dtype cast for media that lies outside the current extend](https://github.com/sgl-project/sglang/pull/58980) | 0.70 | — | 0 |  |
| 63 | SGLang | 已合入 | [[Feat] model-runner: Fence shared graph-pool memory behind off-stream reader events](https://github.com/sgl-project/sglang/pull/59170) | 0.70 | — | 0 |  |
| 64 | SGLang | 已合入 | [[Feat] scheduler: Accept an event timestamp in record_scheduler_idle](https://github.com/sgl-project/sglang/pull/59184) | 0.70 | — | 0 |  |
| 65 | SGLang | 已合入 | [[Perf] mem_cache: Fence only the pages a stream reader holds when packing unified-memory ends](https://github.com/sgl-project/sglang/pull/59233) | 0.70 | — | 0 |  |
| 66 | SGLang | 新 PR | [[Feat] diffusion: Load original Wan-layout weights into the Qwen-Image VAE](https://github.com/sgl-project/sglang/pull/59347) | 0.70 | — | 5 |  |
| 67 | SGLang | 新 PR | [[Feat] function_call: Support tools + response_format=json_schema via generic OrFormat structural tag](https://github.com/sgl-project/sglang/pull/59436) | 0.69 | — | 3 |  |
| 68 | SGLang | 新 PR | [[Perf] cp: fill interleaved MoE token count on device](https://github.com/sgl-project/sglang/pull/59291) | 0.69 | — | 1 |  |
| 69 | Mooncake | 已合入 | [[P2PStore] Port client buffer allocation and explicit hugepage support from main](https://github.com/kvcache-ai/Mooncake/pull/6598) | 0.69 | — | 0 |  |
| 70 | vLLM | 新 PR | [[Perf][MoE] Add L40S blockwise FP8 config for E=128, N=768](https://github.com/vllm-project/vllm/pull/75393) | 0.69 | — | 3 |  |
| 71 | vLLM | 新 PR | [[Recipe] Add PrimeIntellect/INTELLECT-4](https://github.com/vllm-project/vllm/pull/75484) | 0.69 | — | 3 |  |
| 72 | SGLang | 新 PR | [[Feat] multimodal: Enable MediaArtifactCacheMixin for MiniMax-M3, GLM-4V/5.3, Inkling2, and DeepSeek-V4.1](https://github.com/sgl-project/sglang/pull/59169) | 0.69 | 0.60 | 9 |  |
| 73 | SGLang | 新 PR | [[Perf] qwen4: Fuse HC combine and per-branch RMSNorm on H20](https://github.com/sgl-project/sglang/pull/59262) | 0.68 | — | 3 |  |
| 74 | SGLang | 新 PR | [[Feat] [NPU] weight-cache: Add AscendCL VMM support to vmm_fd](https://github.com/sgl-project/sglang/pull/59292) | 0.68 | — | 3 |  |
| 75 | SGLang | 新 PR | [[Feat] [CPU] tp: Pad uneven shards for TP3 and TP6](https://github.com/sgl-project/sglang/pull/59324) | 0.68 | — | 3 |  |
| 76 | SGLang | 新 PR | [[Perf] sampling: Check simple unbounded stop regexes incrementally on byte-level tokenizers](https://github.com/sgl-project/sglang/pull/59414) | 0.68 | 0.60 | 10 |  |
| 77 | SGLang | 新 PR | [[Perf] Add covariance-aware EPLB for prefill and decode with CUDA graph replay](https://github.com/sgl-project/sglang/pull/59330) | 0.68 | — | 15 |  |
| 78 | vLLM | 新 PR | [[Perf][Parser] Stop compiling unused regexes for lexer terminals](https://github.com/vllm-project/vllm/pull/75382) | 0.68 | — | 2 |  |
| 79 | vLLM | 新 PR | [[Spec Decode] Allow draft_lm_head_quantization with an fp32 target head](https://github.com/vllm-project/vllm/pull/75378) | 0.68 | 0.60 | 9 |  |
| 80 | SGLang | 新 PR | [[Perf] diffusion: Reduce Wan LoRA, Hunyuan3D and LTX-2 denoising overhead](https://github.com/sgl-project/sglang/pull/59178) | 0.68 | — | 2 |  |
| 81 | SGLang | 新 PR | [[Perf] diffusion/wan: Tile the bias add for large NVFP4 projections on SM103](https://github.com/sgl-project/sglang/pull/59229) | 0.68 | — | 2 |  |
| 82 | SGLang | 新 PR | [[Perf] diffusion/flux2: Share RoPE loads across packed Q and K heads on SM103](https://github.com/sgl-project/sglang/pull/59376) | 0.68 | — | 2 |  |
| 83 | SGLang | 新 PR | [[Perf] diffusion/anima: Use a BF16 lookup kernel for large erf GELU inputs on SM103](https://github.com/sgl-project/sglang/pull/59403) | 0.68 | — | 2 |  |
| 84 | LMCache | 已合入 | [[Core] Add 2D lookup-and-lock to the L2 adapter interface](https://github.com/LMCache/LMCache/pull/7540) | 0.68 | — | 0 |  |
| 85 | PyTorch | 新 PR | [Add recompile hints when swapping autograd.Function staticmethod and classmethod helpers](https://github.com/pytorch/pytorch/pull/210207) | 0.67 | — | 2 |  |
| 86 | vLLM | 新 PR | [[RL][AuxOutput] Add single-pass multi-field reader read_aux_fields(_batch)](https://github.com/vllm-project/vllm/pull/75410) | 0.67 | — | 2 |  |
| 87 | vLLM | 新 PR | [[Model] Generalize low-precision QSA sparse attention and indexer support](https://github.com/vllm-project/vllm/pull/75455) | 0.67 | — | 2 |  |
| 88 | SGLang | 新 PR | [[Perf] [NPU] dspark: Share the decode graph memory pool between target and draft](https://github.com/sgl-project/sglang/pull/59147) | 0.67 | — | 2 |  |
| 89 | SGLang | 新 PR | [[Perf] mem_cache: Coalesce queued MooncakeDirectLinker offload batches](https://github.com/sgl-project/sglang/pull/59185) | 0.67 | — | 2 |  |
| 90 | SGLang | 新 PR | [[Feat] speculative: support return_sampling_mask for EAGLE/EAGLE3/NEXTN](https://github.com/sgl-project/sglang/pull/59222) | 0.67 | — | 2 |  |
| 91 | SGLang | 新 PR | [[Feat] mistral_large_5: Support Mistral 5 NemoChonk (Nano and Flash)](https://github.com/sgl-project/sglang/pull/59290) | 0.67 | — | 2 |  |
| 92 | SGLang | 新 PR | [[Perf] [NVIDIA] quantization: Fuse NVFP4_AWQ pre_quant_scale into fp4_quantize on Blackwell](https://github.com/sgl-project/sglang/pull/59327) | 0.67 | — | 2 |  |
| 93 | SGLang | 新 PR | [[Feat] [AMD] DSpark: Read target logits at a column offset in the sharded accept kernel](https://github.com/sgl-project/sglang/pull/59340) | 0.67 | — | 2 |  |
| 94 | SGLang | 新 PR | [[Feat] moe: Allow DSpark with FlashInfer MegaMoE under DP attention](https://github.com/sgl-project/sglang/pull/59424) | 0.67 | — | 2 |  |
| 95 | Mooncake | 新 PR | [[Perf][PG] Coalesce collective peer-slice copies and respect activeRanks](https://github.com/kvcache-ai/Mooncake/pull/6608) | 0.67 | — | 3 |  |
| 96 | Mooncake | 新 PR | [[Perf][Store] Group multi-buffer RDMA transfers by target endpoint](https://github.com/kvcache-ai/Mooncake/pull/6614) | 0.67 | — | 3 |  |
| 97 | Megatron-LM | 新 PR | [[Dev] Support sigmoid output gating in Gated DeltaNet](https://github.com/NVIDIA/Megatron-LM/pull/10839) | 0.67 | — | 2 |  |
| 98 | PyTorch | 新 PR | [[ROCm] Allow 64 bit index for MIOpen weight gradient path](https://github.com/pytorch/pytorch/pull/210112) | 0.67 | — | 2 |  |
| 99 | NIXL | 新 PR | [libfabric: Enable the verbs provider](https://github.com/ai-dynamo/nixl/pull/2968) | 0.66 | — | 3 |  |
| 100 | vLLM | 新 PR | [[Perf][Model Runner V2] Pass top_k_max to FlashInfer top-k/top-p sampling](https://github.com/vllm-project/vllm/pull/75385) | 0.66 | — | 0 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 7735 tokens · 输出 2374 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-19`；强制重算：加 `--force`。
