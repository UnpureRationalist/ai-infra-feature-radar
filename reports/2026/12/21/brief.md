# 2026-12-21 · Infra Feature Radar

> 追踪窗口：2026-12-20 00:00 – 2026-12-21 00:00（Asia/Shanghai）
> 扫描 PR 532 条 / Release 0 个 · 新项目 0 个 · 论文 0 篇 · 筛选出 149 条追踪候选 · 已落地/发布 25 条 · 新提案 124 条

## DeepSeek 动态

新开源项目 0 · 新论文 0 · Release 0 · PR 2

### 值得看的 PR

- **0.54** [Allow calling get_comm_stream without a buffer](https://github.com/deepseek-ai/DeepEP/pull/869) — DeepEP · 将 deep_ep.comm.get_comm_stream() 的 buffer 参数改为可选，使模块级函数可无参调用，同时保留 EPBuffer 与 EngramBuffer 的实例方法行为。
- **0.54** [Add empty-dimension early return to einsum("bmk,bnk->mn")](https://github.com/deepseek-ai/DeepGEMM/pull/579) — DeepGEMM · 为 einsum("bmk,bnk->mn") 增加空维度提前返回，避免 m/n 为 0 时除零触发 SIGFPE，以及 s/k 为 0 时 cuTensorMapEncodeTiled 报 CUDA_ERROR_INVALID_VALUE。

## 已落地 / 新发布

### 2. [[Feat] scheduler: Add opt-in ignore_stop_in_reasoning (Anthropic default) with exact stop trim](https://github.com/sgl-project/sglang/pull/59451)
`SGLang` · 已合入 · @JustinTong0323 · 推理/服务

**综合 0.84**（规则 0.87 / LLM 0.80）

> 解决推理模型在思考块中引用 stop 序列导致的协议冲突，对推理服务的 API 兼容性和输出正确性有实际影响。

**摘要**：在调度器中新增可选的 ignore_stop_in_reasoning 开关（Anthropic 默认行为），并实现精确的 stop 序列裁剪，区分 OpenAI 与 Anthropic 的停止序列语义。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：推理/服务；2 评论 / 0 reaction；改动：54 files, +1535/-172；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/59451) · [Files changed](https://github.com/sgl-project/sglang/pull/59451/files)

### 3. [[Perf] diffusion: Reduce eager dispatch, Triton launch and Anima LoRA overhead](https://github.com/sgl-project/sglang/pull/59183)
`SGLang` · 已合入 · @mickqian · Kernel/编译、KV Cache/显存、RL/后训练

**综合 0.83**（规则 0.85 / LLM 0.80）

> 减少 host 侧调度与 kernel 启动开销，直接改善小 kernel 和 host-bound 场景的推理延迟。

**摘要**：优化 diffusion 路径的 eager dispatch、Triton kernel 启动和 Anima LoRA 开销：移除重复的自定义算子注册实现，复用未合并 LoRA 的 Anima 文本 K/V，并让 FA4 wrapper 更快。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：Kernel/编译 / KV Cache/显存；4 评论 / 0 reaction；改动：18 files, +443/-227；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/59183) · [Files changed](https://github.com/sgl-project/sglang/pull/59183/files)

### 4. [[Feat] function_call: Support tools + response_format=json_schema via generic OrFormat structural tag](https://github.com/sgl-project/sglang/pull/59436)
`SGLang` · 已合入 · @JustinTong0323 · RL/后训练、训练系统

**综合 0.83**（规则 0.85 / LLM 0.80）

> 修复结构化输出与工具调用同时启用时的约束丢失和请求失败问题，提升 function calling 场景的可用性。

**摘要**：新增通用 OrFormat 结构标签，使 tools 与 response_format=json_schema/json_object 可以组合，覆盖 21 个标准 tool-call parser 及 Kimi-K3。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：RL/后训练 / 训练系统；3 评论 / 0 reaction；改动：18 files, +1304/-29；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/59436) · [Files changed](https://github.com/sgl-project/sglang/pull/59436/files)

### 5. [[Feat] diffusion: Add residency apply/commit/rollback and layerwise teardown](https://github.com/sgl-project/sglang/pull/58534)
`SGLang` · 已合入 · @mickqian · KV Cache/显存、Kernel/编译、模型/架构

**综合 0.82**（规则 0.84 / LLM 0.80）

> 为多组件/分层驻留管理提供可回滚的内存迁移基础，降低显存与 pinned host memory 调度风险。

**摘要**：为 diffusion 新增 residency 的 apply/commit/rollback 库和 layerwise teardown，支持按顺序释放设备内存与 HostPin 后再占用，并可精确回滚放置状态。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：KV Cache/显存 / Kernel/编译；5 评论 / 0 reaction；改动：5 files, +1126/-9；项目优先级 0.98

[打开 GitHub](https://github.com/sgl-project/sglang/pull/58534) · [Files changed](https://github.com/sgl-project/sglang/pull/58534/files)

### 6. [[Store] Add IncrementalNodeMap and use incremental linear hashing in ObjectRoute](https://github.com/kvcache-ai/Mooncake/pull/6502)
`Mooncake` · 已合入 · @liulifox233 · KV Cache/显存、RL/后训练、推理/服务

**综合 0.82**（规则 0.83 / LLM 0.80）

> 缓解大规模 key 增长时 BatchPut 的尾延迟尖峰，对分布式 KV cache 存储的稳定性有直接价值。

**摘要**：在 ObjectRoute 中引入 IncrementalNodeMap，并使用增量线性哈希替代会触发阻塞式 rehash 的 std::unordered_map 分片。

**入选理由**：标题命中新增功能 / 增强模式；已合入；方向：KV Cache/显存 / RL/后训练；9 评论 / 0 reaction；改动：5 files, +1108/-22；项目优先级 0.88

[打开 GitHub](https://github.com/kvcache-ai/Mooncake/pull/6502) · [Files changed](https://github.com/kvcache-ai/Mooncake/pull/6502/files)

## 新提案 / 进行中

- **0.86** [[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) — SGLang · 新 PR — 为 Amazon-FAR Ora 实时全模态动作模型新增原生 SGLang 支持，覆盖 BF16/FP8/NVFP4 及 DFlash2 drafter 共六个官方 checkpoint，并支持混合精度权重流式加载。
- **0.81** [[Perf][KV Offload] Overlap async KV offload loads with forward pass](https://github.com/vllm-project/vllm/pull/75985) — vLLM · 新 PR — 将延迟的异步 KV offload 加载与当前 step 的 forward pass 重叠，通过把 start_load_kv 推迟到 post_forward 并调整 compute-stream 等待时机，避免 H2D 拷贝被前向与采样 kernel 阻塞。
- **0.81** [[Perf] diffusion: Add SM100 FlashInfer cute-dsl FMHA backend and B200 hybrid routing](https://github.com/sgl-project/sglang/pull/59780) — SGLang · 新 PR — 为 diffusion 新增 SM100 上的 FlashInfer cute-dsl FMHA 后端，并在 B200 上按注意力形状在 cuDNN SDPA 与 cute-dsl 之间做混合路由，可通过环境变量开关。
- **0.79** [[Perf] [Ascend] Add Ascend 950 (arch35) TileLang-Ascend T.SimdVF kernels for Muse Glimmer, softcap argmax, and DFlash topk16](https://github.com/sgl-project/sglang/pull/59804) — SGLang · 新 PR — 为 Ascend 950（arch35）新增 12 个 TileLang-Ascend T.SimdVF 融合向量 kernel，覆盖 Muse Glimmer 1.5 与 DFlash-2 的 QKV/RoPE、MX 量化、softcap logits、延迟 BF16 argmax 和单遍 BF16 topk16，并接入 LogitsProcessor 与 dflash_candidate_topk。
- **0.74** [[Perf] vision: Fuse NeoX ViT RoPE in Triton and cache invariant grid geometry](https://github.com/sgl-project/sglang/pull/59854) — SGLang · 新 PR — 用 Triton 融合 Qwen2.5-VL/Qwen3-VL/Qwen3.5-VL 视觉编码中的 NeoX ViT RoPE，并缓存不变的 grid 几何信息以消除每步 host sync 与重复计算。
- **0.73** [[Perf] [Ascend] Add Ascend 950 online MXFP8 LM-head, fused Muse Glimmer QKV+gate, and DFlash draft fusion with capture-stable refresh](https://github.com/sgl-project/sglang/pull/59805) — SGLang · 新 PR — 为 Ascend 950（arch35）新增在线 MXFP8 LM-head 缓存、Muse Glimmer 1.5 的融合 QKV+gate 投影，以及 DFlash-2 draft 模型的 MXFP8 与 stacked-KV 融合，并支持 NPUGraph 重放下的原地权重刷新。
- **0.72** [[Perf] diffusion/qwen-image: Keep single-row text prefill capturable](https://github.com/sgl-project/sglang/pull/59907) — SGLang · 新 PR — On Qwen-Image-2.1-Turbo, the first attempt to capture the native text encoder raises a CUDA error when prefill_only copies sequence lengths from pageable CPU memory.…
- **0.72** [[Perf] [NVIDIA] kda: Enable FlashKDA softplus prefill for Kimi Linear on SM90](https://github.com/sgl-project/sglang/pull/59841) — SGLang · 新 PR — 为 SM90 上 Kimi Linear 的 prefill 接入支持无下界 softplus gate 的 FlashKDA 算子，使 --linear-attn-prefill-backend flashkda 不再回退到 Triton。

## 全部追踪

| # | 项目 | 事件 | 标题 | 综合 | LLM | 评论 | 改动 |
|---|---|---|---|---|---|---|---|
| 1 | SGLang | 新 PR | [[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | 0.86 | 0.80 | 22 | 56 files, +2874/-124 |
| 2 | SGLang | 已合入 | [[Feat] scheduler: Add opt-in ignore_stop_in_reasoning (Anthropic default) with exact stop trim](https://github.com/sgl-project/sglang/pull/59451) | 0.84 | 0.80 | 2 | 54 files, +1535/-172 |
| 3 | SGLang | 已合入 | [[Perf] diffusion: Reduce eager dispatch, Triton launch and Anima LoRA overhead](https://github.com/sgl-project/sglang/pull/59183) | 0.83 | 0.80 | 4 | 18 files, +443/-227 |
| 4 | SGLang | 已合入 | [[Feat] function_call: Support tools + response_format=json_schema via generic OrFormat structural tag](https://github.com/sgl-project/sglang/pull/59436) | 0.83 | 0.80 | 3 | 18 files, +1304/-29 |
| 5 | SGLang | 已合入 | [[Feat] diffusion: Add residency apply/commit/rollback and layerwise teardown](https://github.com/sgl-project/sglang/pull/58534) | 0.82 | 0.80 | 5 | 5 files, +1126/-9 |
| 6 | Mooncake | 已合入 | [[Store] Add IncrementalNodeMap and use incremental linear hashing in ObjectRoute](https://github.com/kvcache-ai/Mooncake/pull/6502) | 0.82 | 0.80 | 9 | 5 files, +1108/-22 |
| 7 | vLLM | 新 PR | [[Perf][KV Offload] Overlap async KV offload loads with forward pass](https://github.com/vllm-project/vllm/pull/75985) | 0.81 | 0.80 | 9 | 21 files, +963/-99 |
| 8 | SGLang | 新 PR | [[Perf] diffusion: Add SM100 FlashInfer cute-dsl FMHA backend and B200 hybrid routing](https://github.com/sgl-project/sglang/pull/59780) | 0.81 | 0.80 | 9 | 9 files, +2762/-104 |
| 9 | SGLang | 已合入 | [[Feat] diffusion: Load original Wan-layout weights into the Qwen-Image VAE](https://github.com/sgl-project/sglang/pull/59347) | 0.80 | — | 5 | 3 files, +225/-103 |
| 10 | Megatron-LM | 已合入 | [[recipes] Add Qwen3.5-VL native SFT and mock-data pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10760) | 0.80 | 0.60 | 16 | 17 files, +3132/-0 |
| 11 | Megatron-LM | 已合入 | [[recipes] Add the Inkling 2 Small image-text SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10731) | 0.79 | 0.60 | 22 | 8 files, +1978/-30 |
| 12 | SGLang | 新 PR | [[Perf] [Ascend] Add Ascend 950 (arch35) TileLang-Ascend T.SimdVF kernels for Muse Glimmer, softcap argmax, and DFlash topk16](https://github.com/sgl-project/sglang/pull/59804) | 0.79 | 0.80 | 4 | 4 files, +1226/-7 |
| 13 | SGLang | 已合入 | [[Perf] [NVIDIA] attention: Load the SM120 FA4 relative bias with ldmatrix](https://github.com/sgl-project/sglang/pull/55118) | 0.79 | — | 2 | 3 files, +30/-19 |
| 14 | Megatron-LM | 已合入 | [[recipes] Add Muse image-text SFT and pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10762) | 0.78 | 0.60 | 15 | 9 files, +1232/-23 |
| 15 | Megatron-LM | 已合入 | [[recipes] Add Gemma 4 VL 26B-A4B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10732) | 0.78 | 0.60 | 13 | 8 files, +1408/-1 |
| 16 | Mooncake | 已合入 | [[Perf][PG] Coalesce collective peer-slice copies and respect activeRanks](https://github.com/kvcache-ai/Mooncake/pull/6608) | 0.77 | — | 3 | 3 files, +370/-73 |
| 17 | vLLM | 已合入 | [[Recipe] Add meta-models/Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75897) | 0.77 | — | 3 | 1 files, +197/-0 |
| 18 | SGLang | 已合入 | [[Perf] diffusion/zimage: Reuse refined captions during eager denoising](https://github.com/sgl-project/sglang/pull/59827) | 0.77 | — | 2 | 2 files, +148/-26 |
| 19 | vLLM | 已合入 | [[Recipe] Add RTX 4090 to NVFP4 for Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75957) | 0.76 | — | 4 | 1 files, +59/-4 |
| 20 | SGLang | 已合入 | [[Perf] disagg: Build NIXL copy ranges from NumPy runs](https://github.com/sgl-project/sglang/pull/59704) | 0.76 | — | 3 | 2 files, +3/-18 |
| 21 | SGLang | 已合入 | [[Perf] small_copy: Compile one Triton kernel for every batch size](https://github.com/sgl-project/sglang/pull/59533) | 0.75 | — | 1 | 3 files, +62/-27 |
| 22 | vLLM | 已合入 | [[Perf][Frontend] Reduce history copies and retention in offline beam search](https://github.com/vllm-project/vllm/pull/70110) | 0.75 | 0.60 | 10 | 4 files, +113/-22 |
| 23 | SGLang | 已合入 | [[Feat] mem_cache: Support post-capture KV sizing under decode context parallelism (5/6)](https://github.com/sgl-project/sglang/pull/55306) | 0.75 | 0.60 | 5 | 8 files, +183/-23 |
| 24 | vLLM | 已合入 | [[Recipe] Add RTX 5090 / RTX Pro 6000 and default DGX Spark to NVFP4 for Muse-Glimmer-1.5-30B](https://github.com/vllm-project/vllm/pull/75925) | 0.75 | — | 3 | 1 files, +31/-11 |
| 25 | SGLang | 已合入 | [[Feat] mem_cache: Support post-capture KV sizing under DP attention (6/6)](https://github.com/sgl-project/sglang/pull/55307) | 0.74 | 0.60 | 4 | 7 files, +199/-22 |
| 26 | SGLang | 新 PR | [[Perf] vision: Fuse NeoX ViT RoPE in Triton and cache invariant grid geometry](https://github.com/sgl-project/sglang/pull/59854) | 0.74 | 0.60 | 9 | 11 files, +1533/-229 |
| 27 | SGLang | 新 PR | [[Perf] [Ascend] Add Ascend 950 online MXFP8 LM-head, fused Muse Glimmer QKV+gate, and DFlash draft fusion with capture-stable refresh](https://github.com/sgl-project/sglang/pull/59805) | 0.73 | 0.60 | 7 | 11 files, +3208/-84 |
| 28 | SGLang | 新 PR | [[Perf] diffusion/qwen-image: Keep single-row text prefill capturable](https://github.com/sgl-project/sglang/pull/59907) | 0.72 | — | 2 | 3 files, +27/-8 |
| 29 | SGLang | 新 PR | [[Perf] [NVIDIA] kda: Enable FlashKDA softplus prefill for Kimi Linear on SM90](https://github.com/sgl-project/sglang/pull/59841) | 0.72 | 0.60 | 11 | 5 files, +841/-63 |
| 30 | SGLang | 新 PR | [[Perf] [Ascend] Enable DFlash-2 compact ragged verify, dual-length FIA v2 NPUGraph replay, adaptive draft width, and compact aux overlap on NPU](https://github.com/sgl-project/sglang/pull/59806) | 0.71 | — | 7 |  |
| 31 | SGLang | 新 PR | [[Perf] [NVIDIA] dsv41-flash: Speed up verification and MXFP4 serving on Hopper](https://github.com/sgl-project/sglang/pull/59930) | 0.71 | — | 5 |  |
| 32 | vLLM | 新 PR | [[Model][ROCm] Enable Mistral 5 NemoChonk Nano on gfx942 (MI300X)](https://github.com/vllm-project/vllm/pull/75856) | 0.70 | — | 5 |  |
| 33 | SGLang | 已合入 | [[Perf] dp-attention: Materialize MLP-sync GPU token counts lazily, off decode graph replay](https://github.com/sgl-project/sglang/pull/59755) | 0.70 | — | 0 |  |
| 34 | SGLang | 已合入 | [[Perf] cuda_graph: Replay the full prefill graph for reads at selected prompt positions](https://github.com/sgl-project/sglang/pull/59756) | 0.70 | — | 0 |  |
| 35 | SGLang | 已合入 | [[Perf] logprob: Copy per-request selected-token logprob tensors to the host with their batch](https://github.com/sgl-project/sglang/pull/59760) | 0.70 | — | 0 |  |
| 36 | SGLang | 已合入 | [[Feat] profiler: Emit step_lens spans for generation steps without a host copy of seq_lens](https://github.com/sgl-project/sglang/pull/59761) | 0.70 | — | 0 |  |
| 37 | PyTorch | 新 PR | [[functorch][HOP] Add vmap batching rule for torch.while_loop](https://github.com/pytorch/pytorch/pull/210471) | 0.70 | — | 5 |  |
| 38 | PyTorch | 新 PR | [[Inductor] Add _debug_assert_fused option to foreach_map](https://github.com/pytorch/pytorch/pull/210474) | 0.70 | — | 5 |  |
| 39 | SGLang | 新 PR | [[Perf] multimodal: Cut VLM pre-forward host latency across token expansion, feature hashing, and IPC/VMM lease recycling](https://github.com/sgl-project/sglang/pull/59853) | 0.69 | — | 3 |  |
| 40 | PyTorch | 新 PR | [[ROCm] Add a FlyDSL deterministic segmented row scatter-add for _index_put_impl_](https://github.com/pytorch/pytorch/pull/210409) | 0.69 | — | 4 |  |
| 41 | PyTorch | 新 PR | [Add a review guide for agent sandbox manifests](https://github.com/pytorch/pytorch/pull/210441) | 0.69 | — | 4 |  |
| 42 | PyTorch | 新 PR | [[dynamo][repro] Support higher-order operators end-to-end in fx_graph_runnable](https://github.com/pytorch/pytorch/pull/210472) | 0.69 | — | 4 |  |
| 43 | vLLM | 新 PR | [[Perf][MoE] Add fused on-the-fly MXFP4 W4A16 Triton MoE kernels for OCP_MX emulation](https://github.com/vllm-project/vllm/pull/75880) | 0.69 | — | 3 |  |
| 44 | vLLM | 新 PR | [[Perf][Mistral5] Run the GDP decay/beta projection on ll_bf16_gemm on SM12x](https://github.com/vllm-project/vllm/pull/75946) | 0.69 | — | 3 |  |
| 45 | vLLM | 新 PR | [[Perf][MoE] Fuse CUTLASS NVFP4 and MXFP4 MoE finalize epilogue with moe_unpermute](https://github.com/vllm-project/vllm/pull/75948) | 0.69 | — | 3 |  |
| 46 | SGLang | 新 PR | [[Perf] attention: Reuse the split reduction LSE in Triton DCP decode](https://github.com/sgl-project/sglang/pull/59885) | 0.69 | 0.60 | 3 | 2 files, +74/-19 |
| 47 | SGLang | 新 PR | [[Perf] [AMD] dsa: Split GLM's prefill indexer rows across the TP ranks on gfx942](https://github.com/sgl-project/sglang/pull/59699) | 0.68 | — | 3 |  |
| 48 | SGLang | 新 PR | [[Perf] diffusion: Fuse online FP8/MXFP8 QKV weights in Wan2.2 and harden MXFP8 bias/ignored_layers](https://github.com/sgl-project/sglang/pull/59828) | 0.68 | — | 2 |  |
| 49 | SGLang | 新 PR | [[Perf] diffusion/sensenova: Write paired CFG projections directly into the output](https://github.com/sgl-project/sglang/pull/59895) | 0.68 | — | 2 |  |
| 50 | PyTorch | 新 PR | [[inductor] Add Triton TMA symmetric_mm kernel for SM90 and CuTeDSL-free SM100](https://github.com/pytorch/pytorch/pull/210394) | 0.68 | — | 3 |  |
| 51 | vLLM | 新 PR | [[Metrics] Add start_ts to SchedulerIterationDetails](https://github.com/vllm-project/vllm/pull/75882) | 0.67 | — | 2 |  |
| 52 | vLLM | 新 PR | [[Mamba/GDN] Add opt-in int8 SSM state compaction (--mamba-ssm-cache-dtype int8)](https://github.com/vllm-project/vllm/pull/75885) | 0.67 | — | 2 |  |
| 53 | vLLM | 新 PR | [[Attention] Support nvfp4_4over6 KV cache on FlashInfer FA2 path](https://github.com/vllm-project/vllm/pull/75999) | 0.67 | — | 2 |  |
| 54 | SGLang | 新 PR | [[Perf] [AMD] quantization/fp8: Fuse the fp8 quant into the block-scale GEMM for GLM-5.3 and MiniMax-M3.1-Flash decode on gfx942](https://github.com/sgl-project/sglang/pull/59786) | 0.67 | — | 2 |  |
| 55 | SGLang | 新 PR | [[Perf] constrained: Execute grammar on TP leader only and replace all_reduce(MIN) token sync with broadcast](https://github.com/sgl-project/sglang/pull/59829) | 0.67 | — | 2 |  |
| 56 | SGLang | 新 PR | [[Perf] [AMD] layernorm: Use fused ROCm Triton RMSNorm when AITER and vLLM ops are unavailable](https://github.com/sgl-project/sglang/pull/59887) | 0.67 | — | 2 |  |
| 57 | SGLang | 新 PR | [[Perf] diffusion: Support non-uniform Ulysses head-group pipelining and SM100 >=4-head grouping](https://github.com/sgl-project/sglang/pull/59781) | 0.66 | — | 1 |  |
| 58 | vLLM | 新 PR | [[Perf][Tokenizer] Cache added_vocab and special token sets in detokenizer_utils](https://github.com/vllm-project/vllm/pull/75908) | 0.66 | — | 1 |  |
| 59 | vLLM | 新 PR | [[Perf][Frontend] Batch logprob token decoding in the Python derenderer](https://github.com/vllm-project/vllm/pull/75910) | 0.66 | — | 1 |  |
| 60 | vLLM | 新 PR | [[Perf][Multimodal] Share large OpenCV frame buffers across the decode process boundary](https://github.com/vllm-project/vllm/pull/75933) | 0.66 | — | 1 |  |
| 61 | vLLM | 新 PR | [[Kernel] Support scaled_fp4_quant and guard SM100+ NVFP4 fusions below SM100](https://github.com/vllm-project/vllm/pull/75940) | 0.66 | — | 1 |  |
| 62 | vLLM | 新 PR | [[Perf][Scheduler] Skip unnecessary encoder work during decode](https://github.com/vllm-project/vllm/pull/75961) | 0.66 | — | 1 |  |
| 63 | vLLM | 新 PR | [[Perf][Attention] Token-shard decode steps in ShardQ on FlashMLA](https://github.com/vllm-project/vllm/pull/75963) | 0.66 | — | 1 |  |
| 64 | SGLang | 新 PR | [[Perf] constrained: Pool grammar masks, compact mixed batches, and vectorize Triton bitmask apply](https://github.com/sgl-project/sglang/pull/59722) | 0.65 | — | 1 |  |
| 65 | SGLang | 新 PR | [[Perf] [NPU] speculative: Enable record_stream_each and persistent Mamba/conv commit kernels](https://github.com/sgl-project/sglang/pull/59814) | 0.65 | — | 1 |  |
| 66 | SGLang | 新 PR | [[Perf] disaggregation: Avoid redundant copies of prepared NIXL indices](https://github.com/sgl-project/sglang/pull/59859) | 0.65 | — | 1 |  |
| 67 | SGLang | 新 PR | [[Perf] tokenizer: Align parallel sampling warmups with reusable Mamba checkpoints](https://github.com/sgl-project/sglang/pull/59863) | 0.65 | — | 1 |  |
| 68 | SGLang | 新 PR | [[Perf] diffusion/mova: Fuse the fp64 interleaved RoPE into one kernel](https://github.com/sgl-project/sglang/pull/59876) | 0.65 | — | 1 |  |
| 69 | SGLang | 新 PR | [[Perf] diffusion: Replay launches for rmsnorm_cast_before_weight_bitexact](https://github.com/sgl-project/sglang/pull/59878) | 0.65 | — | 1 |  |
| 70 | SGLang | 新 PR | [[Perf] diffusion/flux3: Fold the FLUX.3 image-VAE Upsample into one transposed conv](https://github.com/sgl-project/sglang/pull/59882) | 0.65 | — | 1 |  |
| 71 | SGLang | 新 PR | [[Perf] diffusion/flux2: Enable tiled high-quality VAE attention on SM120](https://github.com/sgl-project/sglang/pull/59883) | 0.65 | — | 1 |  |
| 72 | SGLang | 新 PR | [[Perf] diffusion/hidream-o1: Fuse per-head RMSNorm and rotate-half RoPE into one launch](https://github.com/sgl-project/sglang/pull/59898) | 0.65 | — | 1 |  |
| 73 | SGLang | 新 PR | [[Perf] diffusion/sana-wm: Run the bf16 spatial GLU and dense temporal K fast paths on SM120](https://github.com/sgl-project/sglang/pull/59900) | 0.65 | — | 1 |  |
| 74 | SGLang | 新 PR | [[Perf] diffusion/cosmos3: Enable the T==1 fused QK norm+RoPE pack on SM120](https://github.com/sgl-project/sglang/pull/59901) | 0.65 | — | 1 |  |
| 75 | SGLang | 新 PR | [[Perf] diffusion/sana: Fold the GLUMBConv inverted 1x1 and depthwise GLU on SM120](https://github.com/sgl-project/sglang/pull/59902) | 0.65 | — | 1 |  |
| 76 | SGLang | 新 PR | [[Perf] diffusion/ltx2: Fuse the interleaved RoPE into one Triton kernel](https://github.com/sgl-project/sglang/pull/59903) | 0.65 | — | 1 |  |
| 77 | SGLang | 新 PR | [[Perf] diffusion/hunyuanvideo: Fuse GELU+cat over the strided MLP slice](https://github.com/sgl-project/sglang/pull/59904) | 0.65 | — | 1 |  |
| 78 | SGLang | 新 PR | [[Perf] diffusion/wan-vae: Fuse the gate-enabled RMSNorm+SiLU with the causal-conv input build](https://github.com/sgl-project/sglang/pull/59909) | 0.65 | — | 1 |  |
| 79 | SGLang | 新 PR | [[Perf] diffusion/wan-animate-2: Fuse the interleaved RoPE into one Triton kernel](https://github.com/sgl-project/sglang/pull/59910) | 0.65 | — | 1 |  |
| 80 | SGLang | 新 PR | [[Perf] diffusion/sana-video2: Fuse the width-2560 RMSNorm chain and the SwiGLU SiLU-mul](https://github.com/sgl-project/sglang/pull/59913) | 0.65 | — | 1 |  |
| 81 | SGLang | 新 PR | [[Perf] diffusion/krea2: Fuse the SwiGLU SiLU-mul and the AdaLN-gated residual adds](https://github.com/sgl-project/sglang/pull/59914) | 0.65 | — | 1 |  |
| 82 | SGLang | 新 PR | [[Perf] diffusion/minimax-h3-vae: Store the fused decoder's normed rows in the autocast dtype on CUDA](https://github.com/sgl-project/sglang/pull/59915) | 0.65 | — | 1 |  |
| 83 | SGLang | 新 PR | [[Perf] diffusion/kandinsky6-sr: Fuse the fp32 residual gate with residual_gate_fp32](https://github.com/sgl-project/sglang/pull/59916) | 0.65 | — | 1 |  |
| 84 | SGLang | 新 PR | [[Perf] diffusion/magi2: Fuse TurboVAE channel RMSNorm + activation (bit-exact)](https://github.com/sgl-project/sglang/pull/59917) | 0.65 | — | 1 |  |
| 85 | SGLang | 新 PR | [[Perf] diffusion/hunyuan-image-3: Fuse the 2D split-half RoPE into one Triton kernel](https://github.com/sgl-project/sglang/pull/59918) | 0.65 | — | 1 |  |
| 86 | SGLang | 新 PR | [[Perf] quantization: replace double repeat_interleave in block_quant_dequant with fused Triton kernel](https://github.com/sgl-project/sglang/pull/59921) | 0.65 | — | 1 |  |
| 87 | Mooncake | 新 PR | [[Perf][Store] Deduplicate openSegment calls within TransferSubmitter::submit_batch](https://github.com/kvcache-ai/Mooncake/pull/6666) | 0.65 | — | 0 |  |
| 88 | LMCache | 新 PR | [[Perf][RawBlock] Stop polling in wait_iouring](https://github.com/LMCache/LMCache/pull/7662) | 0.64 | — | 1 |  |
| 89 | verl | 新 PR | [[ckpt, rollout, hardware, perf] feat: optimize sharded_p2p rank_local_bake, event-loop overlap, and UCX PIX binding](https://github.com/verl-project/verl/pull/9383) | 0.64 | — | 1 |  |
| 90 | SGLang | 新 PR | [[Perf] [NVIDIA] dsv41: Write small Hopper WO-A outputs in token-major order](https://github.com/sgl-project/sglang/pull/59795) | 0.63 | — | 0 |  |
| 91 | SGLang | 新 PR | [[Perf] [NVIDIA] dsv41: Defer Hopper verification stats until sparse attention](https://github.com/sgl-project/sglang/pull/59797) | 0.63 | — | 0 |  |
| 92 | PyTorch | 新 PR | [[dynamo] allow set-and-restore of any attribute in HOPs](https://github.com/pytorch/pytorch/pull/210385) | 0.63 | — | 4 |  |
| 93 | vLLM | 新 PR | [[Perf][Distributed] Let the PCIe IPC all-reduce take a latent MoE's row width](https://github.com/vllm-project/vllm/pull/75947) | 0.62 | — | 0 |  |
| 94 | vLLM | 新 PR | [[Perf][Model] Prefetch predicted NVFP4 expert rows and load misses after routing](https://github.com/vllm-project/vllm/pull/76018) | 0.62 | — | 0 |  |
| 95 | verl | 新 PR | [[ckpt, rollout] feat: direct Colocate ShardedP2P weight sync into vLLM WorkerProc](https://github.com/verl-project/verl/pull/9382) | 0.62 | — | 2 |  |
| 96 | SGLang | 新 PR | [[Perf] diffusion: Add topology-aware GPU placement for distributed inference](https://github.com/sgl-project/sglang/pull/59695) | 0.62 | — | 0 |  |
| 97 | SGLang | 新 PR | [[Perf] [Ascend] dsv4: Reuse low-ratio KV bounds across layers](https://github.com/sgl-project/sglang/pull/59700) | 0.62 | — | 0 |  |
| 98 | SGLang | 新 PR | [[Perf] models: Enable fused RoPE+KV store for Qwen2, Qwen2-MoE, Llama](https://github.com/sgl-project/sglang/pull/59716) | 0.62 | — | 0 |  |
| 99 | SGLang | 新 PR | [[Perf] [Ascend] dsv4: Fuse BF16 cache writes and clear padded attention rows on A3](https://github.com/sgl-project/sglang/pull/59731) | 0.62 | — | 0 |  |
| 100 | SGLang | 新 PR | [[Perf] [Ascend] moe: Fuse input preparation for V4.1 MegaMoE](https://github.com/sgl-project/sglang/pull/59737) | 0.62 | — | 0 |  |

---

规则分由 Feature 信号、阶段（合入 / Release / 新项目 / 论文 / 新 PR）、社区热度、项目优先级、改动范围合成；配置了 LLM 时，对规则分靠前的候选生成中文摘要并用 importance 微调排序。没能用 LLM 的条目自动降级为描述摘录。

本次生成 LLM 用量：4 次调用 · 输入 8671 tokens · 输出 2421 tokens · 缓存命中 0 次。

自检：`python -m infra_radar digest --day 2026-12-21`；强制重算：加 `--force`。
