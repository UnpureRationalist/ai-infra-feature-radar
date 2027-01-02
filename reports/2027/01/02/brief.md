# 2027-01-02 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2027-01-01 00:00 – 2027-01-02 00:00（Asia/Shanghai）
> 关键动态 187 条（已落地 34 / 在途 153）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Perf][KV Offload] Skip idle write-candidate tracking and preemption scans](https://github.com/vllm-project/vllm/pull/78508)
`vLLM` · 性能优化 · 已落地

vLLM 围绕 KV Offload 提交了多项性能优化：跳过空闲写候选跟踪与抢占扫描、直接固定 commit pin 并批量统计首次需求指标、向量化 CopyPlanner 的规范拷贝规划、跳过排队请求的陈旧块扫描，以及减少二级存储满时的重复 store 重试。

> 这些改动直接降低调度线程与 GPU worker 线程在 KV 卸载路径上的 CPU 开销，对长上下文、多级存储场景下的解码延迟和吞吐有实际影响。

证据：[[Perf][KV Offload] Skip idle write-candidate tracking and preemption scans](https://github.com/vllm-project/vllm/pull/78508)；[[Perf][KV Offload] Transfer commit pins directly and batch first-demand metrics in prepare_load](https://github.com/vllm-project/vllm/pull/79362)；[[Perf][KV Offload] Vectorize CopyPlanner._fill_canonical_ops across homogeneous layers](https://github.com/vllm-project/vllm/pull/79542)；[[Perf][KV Offload] Skip queued requests in the stale block scan](https://github.com/vllm-project/vllm/pull/79417)；[[Perf][KV Offload] Reduce store retries while the tier is full](https://github.com/vllm-project/vllm/pull/79511)

### 2. [[Feat] diffusion: Add non-expert LoRA support for MAGI-2](https://github.com/sgl-project/sglang/pull/63132)
`SGLang` · 新功能 · 已落地

SGLang 为 MAGI-2 Base 与 Preview/Refiner 增加非专家 LoRA 支持，使服务时 LoRA（--lora-path、set_lora、按请求 LoRA）和 RL 后训练 IPC LoRA 更新可用，同时显式拒绝 MoE 专家/路由 LoRA。

> 扩展了扩散模型的多 LoRA 服务与 RL 训练更新能力，对多租户推理和在线后训练负载有直接价值。

证据：[[Feat] diffusion: Add non-expert LoRA support for MAGI-2](https://github.com/sgl-project/sglang/pull/63132)

### 3. [[Feat] diffusion: Add shared sequence collectives, orthogonal FSDP-over-SP x TP, and generalized CFG->SP folding](https://github.com/sgl-project/sglang/pull/63241)
`SGLang` · 新功能 · 已落地

SGLang 在 multimodal_gen 中新增共享序列集合通信原语，支持 FSDP-over-SP 与 TP 的正交组合，并泛化 CFG 到 SP 的折叠，补齐 TP、SP、CFG、DP 与 FSDP2 组合的结构性缺口。

> 使扩散模型推理可更灵活地组合多种并行策略，对大规模多模态生成负载的扩展性和通信效率有重要意义。

证据：[[Feat] diffusion: Add shared sequence collectives, orthogonal FSDP-over-SP x TP, and generalized CFG->SP folding](https://github.com/sgl-project/sglang/pull/63241)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] diffusion: Fused 3D QK-Norm+RoPE CUDA kernel, BNSD GQA SDPA, and add+RMSNorm for SenseNova-U1
- **SGLang** · 性能优化 — [Perf] vlm/unlimited-ocr: Keep spatial crop shapes on host and directly assemble page vision features
- **NIXL** · 新功能 — skills: add nixl-performance
- **vLLM** · 性能优化 — [Perf][KV Offload] Skip store trigger evaluation until the next chunk boundary
- **SGLang** · 性能优化 — [Perf] gpt-oss: Default to FA4 attention on SM120 for BF16 KV caches

## DeepSeek 动态

- [deepseek-harness] Release · v0.4.1-alpha.2 — DeepSeek 发布 v0.4.1-alpha.2，新增网页搜索以文搜图/以图搜图并展示缩略图、会话删除（连带清理子代理/侧边对话/定时任务）以及侧栏 UTF-8 文件编辑保存，同时优化长草稿输入框并修复 MCP 连接、Windows 输入法与 Computer Use 窗口激活等问题。
- [DeepEP] 新功能 · [HybridEP] Support NVSHMEM 3.9+ internal header layout — Fixes #887
Guard #include with __has_include(...) so builds work on NVSHMEM 3.9+ where that header is no longer present while keeping compatibility with older NVSHMEM releases.
Use #if __has_include( ) to pick the NVSHME…

## Strata 动态

- 基础设施 · [Engine] Agnes 3.1 Flash on the existing Qwen4 engine: a 48-layer geometry — Strata 在现有 Qwen4 引擎上新增 Agnes 3.1 Flash 的 48 层几何配置，使其无需新引擎即可运行，并纳入面向 RDNA3 等 GPU 的性能优化包。
- 新功能 · [Engine] ncx: add linear DFlash2 drafter support for NemoChonk — Strata 的 NCX 引擎新增线性 DFlash2 drafter 支持，通过 opt-in 的 --dflash2 FILE 参数为 NemoChonk DFlash2 检查点提供投机解码路径，此前该路径在 NCX 命令/serve 中不可用。
- 新功能 · [Engine] add an opt-in retry for invalid structured chat output — Problem and result

A caller using response_format can receive structured_output_failed even when a second generation could produce a complete object. The server currently leaves recovery to the caller.…

完整关键动态（含在途）：[187](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 7167 tokens · 输出 2086 tokens · 缓存命中 0 次。
