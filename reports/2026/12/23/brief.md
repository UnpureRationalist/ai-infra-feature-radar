# 2026-12-23 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-22 00:00 – 2026-12-23 00:00（Asia/Shanghai）
> 关键动态 228 条（已落地 48 / 在途 180）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852)
`SGLang` · 新功能 · 已落地

SGLang 原生支持 Amazon-FAR Ora 实时全模态动作模型，覆盖 Qwen3.5-9B 混合架构与 DFlash2 drafter 的六个官方 Hugging Face checkpoint，无需外部补丁或 monkey-patch。

> 为多模态实时动作模型提供原生推理支持，涉及混合注意力、量化与 drafter 等推理栈能力，值得关注其部署与性能表现。

证据：[[Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852)

### 3. [feat(inference): expose chat rendering and reply building as ChatRenderer](https://github.com/NVIDIA/Megatron-LM/pull/9579)
`Megatron-LM` · 新功能 · 已落地

What does this PR do?

This PR moves the code that turns a chat request into prompt tokens, and the model's output tokens back into a chat reply, out of the /v1/chat/completions HTTP handler and into a public ChatRendere…

证据：[feat(inference): expose chat rendering and reply building as ChatRenderer](https://github.com/NVIDIA/Megatron-LM/pull/9579)

### 5. [[Feat] hicache: Stream oversized buffer_only storage restores in chunks](https://github.com/sgl-project/sglang/pull/54882)
`SGLang` · 新功能 · 已落地

SGLang 为 HiCache 的 buffer_only 主机内存模式新增分块流式恢复能力：当单次存储命中超过主机暂存区容量时，不再直接放弃并回退到 GPU 重算，而是按块流式物化。

> 该改动避免了共享内存/UMA GPU 上因主机暂存区较小而丢失 L3 缓存命中、导致整段重算的问题，对受限内存环境下的缓存命中率与延迟有直接价值。

证据：[[Feat] hicache: Stream oversized buffer_only storage restores in chunks](https://github.com/sgl-project/sglang/pull/54882)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] [NVIDIA] gdn: Tune SM120 verify V-tiles and fuse lossless tuple commit
- **vLLM** · 基础设施 — [ARM CPU] Optimize MoE combine and update compilation config
- **SGLang** · 新功能 — [Feat] nemotron_shortcut: Offload SDSA index keys through HiCache
- **SGLang** · 新功能 — [Feat] [NPU] dcp: Support Kimi K3.1
- **SGLang** · 性能优化 — [Perf] diffusion: Add SM100 FlashInfer cute-dsl FMHA backend and B200 hybrid routing

## DeepSeek 动态

- [DeepJIT] 新功能 · Add support for per-compile extra disk cache metadata — DeepSeek 合并了支持按编译粒度添加额外磁盘缓存元数据的改动。
- [DeepEP] 新功能 · [Bucket] Support BF16 RDMA reduce-scatter on SM90 / 支持 SM90 上的 BF16 RDMA ReduceScatter — DeepSeek 的 Bucket 项目新增对 SM90（Hopper）上 BF16 RDMA ReduceScatter 的支持：修复了仅 RDMA 通信组下 BucketBuffer.reduce_scatter(comm_precision='bf16') 的 JIT 编译失败问题，将 32 字节向量拆分为两次 16 字节访问，并规避 SM90 不支持的 cvt.rs.bf16x2.f32 指令。

完整关键动态（含在途）：[228](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6021 tokens · 输出 1887 tokens · 缓存命中 0 次。
