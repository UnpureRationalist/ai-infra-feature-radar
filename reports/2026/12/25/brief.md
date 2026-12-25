# 2026-12-25 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-24 00:00 – 2026-12-25 00:00（Asia/Shanghai）
> 关键动态 242 条（已落地 64 / 在途 178）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Perf][KVConnector] Forward-anchored producer send readiness for Mooncake & NIXL Push](https://github.com/vllm-project/vllm/pull/69857)
`vLLM` · 性能优化 · 已落地

vLLM 为 MooncakeConnector 和 NixlPushConnector 引入 Forward-Anchored Ready（FAR）机制，通过在前向完成事件上门控 RDMA WRITE 并延迟 finished_sending 提交，消除重叠执行（PP>=2 或 --async-scheduling）下跨步的 producer KV 交接停顿。

> 该改动直接针对 PD 分离/流水线并行场景中 KV 传输与计算重叠时的调度停顿，对高吞吐推理服务的延迟与吞吐优化有实际价值。

证据：[[Perf][KVConnector] Forward-anchored producer send readiness for Mooncake & NIXL Push](https://github.com/vllm-project/vllm/pull/69857)

### 2. [[Perf] kernels: Blackwell CuTe-DSL MXFP4 MoE, SM12x b12x MXFP8 linear, and NVLS wide-residual push](https://github.com/sgl-project/sglang/pull/59476)
`SGLang` · 性能优化 · 已落地

SGLang 合入一组模型无关的性能改进：新增 Blackwell CuTe-DSL MXFP4 MoE、SM12x b12x MXFP8 线性层与 NVLS 宽残差推送内核，并优化 Tekken/meteorjson 流式解析、批量 ITL 指标和 reasoning_effort 服务能力。

> 这些改动覆盖 Blackwell/SM12x 量化与通信内核以及服务端流式/指标路径，可直接影响推理吞吐、延迟和可观测性。

证据：[[Perf] kernels: Blackwell CuTe-DSL MXFP4 MoE, SM12x b12x MXFP8 linear, and NVLS wide-residual push](https://github.com/sgl-project/sglang/pull/59476)；[[Perf] serving: Fast Tekken/meteorjson streaming, batched ITL metrics, and reasoning_effort](https://github.com/sgl-project/sglang/pull/59475)

### 3. [[Perf] [NVIDIA] fp8: Fuse RMSNorm + 1x128 UE8M0 FP8 quant on Blackwell and extend SwiGLU FP8 fusion to prefill and TP>1](https://github.com/sgl-project/sglang/pull/60985)
`SGLang` · 性能优化 · 已落地

SGLang 在 Blackwell 上融合 RMSNorm 与 1x128 UE8M0 FP8 量化，并将 SwiGLU FP8 融合扩展到 prefill 和 TP>1 场景。

> 减少激活量化内核启动和 BF16 HBM 往返，对 FP8 推理的端到端延迟与带宽利用有直接收益。

证据：[[Perf] [NVIDIA] fp8: Fuse RMSNorm + 1x128 UE8M0 FP8 quant on Blackwell and extend SwiGLU FP8 fusion to prefill and TP>1](https://github.com/sgl-project/sglang/pull/60985)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] attention/triton: Fused on-the-fly decode and row-selective extend for block-16 FP4 KV caches
- **SGLang** · 性能优化 — [Perf] [NVIDIA] dsv41-flash: Gluon paged Indexer kernel that feeds fp4 keys straight to mma_v2
- **Mooncake** · 性能优化 — [Perf][TENT] Batch the RDMA worker's device-selector bookkeeping
- **SGLang** · 性能优化 — [Perf] moe: Fuse clamped SwiGLU and FP8 activation quantization for Triton MoE
- **SGLang** · 性能优化 — [Perf] kernels: Optimize per_token_quant_fp8 with single-pass register tiers and arch-native vector I/O

完整关键动态（含在途）：[242](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：4 次调用 · 输入 5567 tokens · 输出 1638 tokens · 缓存命中 0 次。
