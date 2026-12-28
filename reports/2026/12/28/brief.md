# 2026-12-28 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-27 00:00 – 2026-12-28 00:00（Asia/Shanghai）
> 关键动态 149 条（已落地 50 / 在途 99）· 今日必看 3 条 · 值得扫一眼 5 条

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

### 6. [[Perf] DSA: shard TRT-LLM sparse prefill queries across attention ranks for Mistral Large 4](https://github.com/sgl-project/sglang/pull/59285)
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

- [deepseek-harness] Release · v0.4.0-rc.1 — 中文 | English

作为 0.4.0 系列的首个候选版本，本版本汇总了自 v0.3.0-rc.5 以来的主要用户和开发者相关变更。

新增功能
新增会话全文搜索：侧边栏可搜索会话标题、正文、思考和工具调用内容，并接入模型搜索工具。 @Magolor
新增辅助模型配置，可在标题、翻译、时间线和自动审查功能中按任务选择模型，迁移方式见升级指南。 @tianyicui
工作区支持配置多个本地目录。…
- [deepseek-harness] Release · v0.4.0-alpha.3 — 中文 | English

体验优化
改善长会话界面在输入、加载、切换侧栏时的流畅度。 @imccyu
问题修复
修复上下文压缩摘要请求未沿用当前会话推理档位导致提示缓存失效的问题。 @grllll
其他变更
调整自定义消息来源 MessageSourceMap 合并声明来源为 @deepseek-ai/dsh-llm/types，请按升级指南迁移。…

## Strata 动态

- 基础设施 · [Engine] ncx(hip): LDS-cache IQ2/IQ3 grid LUTs + persistent grid-stride fast3k GEMV — Strata 的 ncx HIP 引擎集中优化 RDNA2 上的量化推理：将 IQ2/IQ3 网格 LUT 缓存到 LDS、加入持久化 grid-stride fast3k GEMV、融合 lm_head 贪心 argmax、流水化 256 MiB 固定内存 O_DIRECT 专家加载、双缓冲 2D 分组 MoE prefill 以及多块 expert combine。
- 新功能 · [Engine] glimmer(sycl): enable --parallel > 1 paged batching with --gpus 2 and Split-KV global attention — Strata 的 glimmer SYCL 引擎在 Intel Arc 双 GPU 上启用 --parallel > 1 的分页批处理，并引入 Split-KV 全局注意力以改善长上下文解码时的 GPU 利用率。
- 新功能 · [Engine] ncx: enable pp_begin / layer-major prefill_super and auto keep_homeless in --peer-pool mode — Strata 引擎在双 GPU 的 --peer-pool 模式下启用了借用大块 prefill（pp_begin，4096 块）和按层主序的 super-batch prefill（prefill_super，最高 32K super-batch），并在本地 RAM 无法覆盖全部非 peer 专家时自动开启 keep_homeless；同时将 peer 落地与暂存缓冲区改为双缓冲。

完整关键动态（含在途）：[149](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：2 次调用 · 输入 2694 tokens · 输出 693 tokens · 缓存命中 13 次。
