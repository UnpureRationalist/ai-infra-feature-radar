# 2026-12-19 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-18 00:00 – 2026-12-19 00:00（Asia/Shanghai）
> 关键动态 194 条（已落地 51 / 在途 143）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Core] Add --kv-cache-host-pinned: host-pinned KV cache on integrated GPUs (GB10, Thor)](https://github.com/vllm-project/vllm/pull/60843)
`vLLM` · 新功能 · 已落地

vLLM 新增 --kv-cache-host-pinned 选项，在 GB10、Thor 等统一内存集成 GPU 上以主机内存（THP + cudaHostRegister）承载 KV cache，使 NIXL 连接器可注册 RDMA 并由 UCX 零拷贝传输。

> 该能力解决了集成 GPU 无法注册零拷贝 RDMA 缓冲区的限制，对多节点 KV cache 传输和分离式推理部署有直接价值。

证据：[[Core] Add --kv-cache-host-pinned: host-pinned KV cache on integrated GPUs (GB10, Thor)](https://github.com/vllm-project/vllm/pull/60843)

### 3. [[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299)
`SGLang` · 新功能 · 已落地

SGLang 在 Mooncake PD 分离场景下新增能力：当 prefill 与 decode 的 attention TP 规模不同时，在 GPU 上收集 SWA 与 DFlash draft-ring 的 head 切片，从而支持 TP-up 部署。

> 这解决了 PD 分离中 prefill/decode 采用不同 TP 规模时，滑动窗口注意力与投机解码 draft KV ring 的注册与数据切分问题，对异构并行部署的推理系统很关键。

证据：[[Feat] disaggregation/mooncake: Gather SWA and draft-ring head slices on GPU for TP-up](https://github.com/sgl-project/sglang/pull/58299)

### 5. [feat(store): add gather read service for owner-push GET](https://github.com/kvcache-ai/Mooncake/pull/6428)
`Mooncake` · 新功能 · 已落地

Introduce GatherReadService / GatherReadClient: a store-owned RPC service (coro_rpc, separate endpoint) that turns a set of source ranges into an owner-initiated RDMA WRITE into the caller's registered destination.…

证据：[feat(store): add gather read service for owner-push GET](https://github.com/kvcache-ai/Mooncake/pull/6428)

## 值得扫一眼

- **vLLM** · 性能优化 — [Perf][Qwen 3.5][XPU]  MXFP8 AG+GEMM for residual SP
- **SGLang** · 性能优化 — [Perf] [SM107] model/ergo: Add persistent experts and split-K GEMM table
- **SGLang** · 新功能 — [Feat] rust-server: Process a request's multimodal input without a /generate
- **SGLang** · 性能优化 — [Perf] spec: presize the EAGLE post-verify graph pool for the largest batch
- **vLLM** · 新功能 — [Kernel][Perf] Add H20 block-FP8 fused MoE config for E=512,N=128 (Qwen3.5-397B-A17B-FP8 TP8, up to 2.0x)

## DeepSeek 动态

- [DeepGEMM-Ascend] 新功能 · feat(urma): distribute Jetties across two planes and support READ — DeepSeek 的 URMA 特性支持将 Jetty 按带宽权重分布到两个平面，并在双平面上注册同一缓冲区、交换监听端口与队列布局，同时新增 READ 支持。

完整关键动态（含在途）：[194](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：4 次调用 · 输入 5584 tokens · 输出 1736 tokens · 缓存命中 0 次。
