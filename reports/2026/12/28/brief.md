# 2026-12-28 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-27 00:00 – 2026-12-28 00:00（Asia/Shanghai）
> 关键动态 138 条（已落地 50 / 在途 88）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Feat] mem_cache: Keep SWA interior resume points across chunks and optimistic prefill](https://github.com/sgl-project/sglang/pull/60652)
`SGLang` · 新功能 · 已落地

SGLang 的 mem_cache 在混合全注意力与滑动窗口注意力（SWA）前缀缓存中，跨 chunk 和乐观 prefill 保留 SWA 内部恢复点，使后续 prompt 可在内部 fork 处恢复前缀匹配。

> 该改动避免因 SWA 窗口缺失而被迫从 chunk 边界重算 prefill，对混合注意力模型的前缀缓存命中率与 prefill 成本有直接影响。

证据：[[Feat] mem_cache: Keep SWA interior resume points across chunks and optimistic prefill](https://github.com/sgl-project/sglang/pull/60652)

### 2. [Support precision-aware FP16 moments with chunked optimizer state offload](https://github.com/NVIDIA/Megatron-LM/pull/10874)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 合并了支持精度感知 FP16 优化器矩（含 fp16/bf16/fp32 混合组合与 --store-param-remainders）并与分块优化器状态卸载配合使用的功能。

> 该功能让大模型训练在降低优化器状态显存占用的同时保持精度感知的 FP16 矩，对显存受限场景下的训练吞吐与稳定性有直接价值。

证据：[Support precision-aware FP16 moments with chunked optimizer state offload](https://github.com/NVIDIA/Megatron-LM/pull/10874)

### 5. [[Perf] DSA: shard TRT-LLM sparse prefill queries across attention ranks for Mistral Large 4](https://github.com/sgl-project/sglang/pull/59285)
`SGLang` · 性能优化 · 已落地

SGLang 为 Mistral Large 4 的 TRT-LLM 稀疏 prefill 引入按 attention rank 分片查询行的优化，使各 rank 只需读取一次 top-k KV 行即可服务所有 head。在并发 8 下，p90 交互性从 27.1 提升到 51.4 tokens/s/user，吞吐从 8,606 提升到 9,433 tokens/GPU-s。

> 该优化直接改善稀疏注意力 prefill 阶段的 KV 读取冗余与交互延迟，对长上下文、高并发推理服务的吞吐和用户体验有实际价值。

证据：[[Perf] DSA: shard TRT-LLM sparse prefill queries across attention ranks for Mistral Large 4](https://github.com/sgl-project/sglang/pull/59285)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] [AMD] quark: Run gfx942 W4A16 MoE batches of up to 64 rows in a FlyDSL kernel
- **SGLang** · 性能优化 — [Perf] [AMD] dsv4: Cut HIP prefill and verify host overhead
- **SGLang** · 性能优化 — [Perf] [AMD] quark: Build the W4A16 MoE expert routing in one Triton kernel
- **SGLang** · 新功能 — [Feat] mem_cache: Keep mid-prompt chunk checkpoints' SWA windows device-only under L1-only interior points
- **vLLM** · 性能优化 — [Perf][Model Runner V2] Skip no-op staged-write flush of BlockTables.num_blocks

## DeepSeek 动态

- [deepseek-harness] Release · v0.4.0-rc.1 — DeepSeek 发布 v0.4.0-rc.1，汇总自 v0.3.0-rc.5 以来的变更，新增会话全文搜索、辅助模型配置和多本地目录工作区，并改善长会话流畅度与后台任务列表。
- [deepseek-harness] Release · v0.4.0-alpha.3 — DeepSeek 发布 v0.4.0-alpha.3，优化长会话界面在输入、加载和切换侧栏时的流畅度，修复上下文压缩摘要请求未沿用当前会话推理档位导致提示缓存失效的问题，并将 MessageSourceMap 的来源声明合并迁移至 @deepseek-ai/dsh-llm/types。

完整关键动态（含在途）：[138](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6223 tokens · 输出 1945 tokens · 缓存命中 0 次。
