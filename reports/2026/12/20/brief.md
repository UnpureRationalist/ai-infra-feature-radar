# 2026-12-20 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-19 00:00 – 2026-12-20 00:00（Asia/Shanghai）
> 关键动态 153 条（已落地 35 / 在途 118）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[Bridge] Add Bridge-local DeepSeek-V4.1 conversion](https://github.com/NVIDIA/Megatron-LM/pull/10406)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 的 Bridge 新增 DeepSeek-V4.1（Flash）本地模型实现、Hugging Face 转换桥接以及 GB300 训练配方，独立于其他 DeepSeek-V4.1 PR 实现。

> 为 DeepSeek-V4.1 提供 Megatron 侧模型与 HF 权重转换路径，便于在 GB300 上开展训练和迁移。

证据：[[Bridge] Add Bridge-local DeepSeek-V4.1 conversion](https://github.com/NVIDIA/Megatron-LM/pull/10406)

### 2. [[recipes] Add EXAONE 4.5 VL 33B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10736)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 批量新增多个原生 SFT/预训练配方，覆盖 EXAONE 4.5 VL 33B、Muse Spark Open、Nemotron-3/3.5、Inkling 2 Small、DeepSeek-V4-Flash 和 Qwen3.5-35B-A3B，均从 Megatron Bridge 移植。

> 这些配方让多类模型可直接在 Megatron-LM 上复现训练配置，降低模型适配和训练启动成本。

证据：[[recipes] Add EXAONE 4.5 VL 33B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10736)；[[recipes] Add Muse Spark Open and Nemotron-3/3.5 native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10761)；[[recipes] Add Inkling 2 Small native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10676)；[[recipes] Add DeepSeek-V4 pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10817)；[[recipes] Add Qwen3.5-35B-A3B native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10735)；[[recipes] Add Beam native SFT recipes](https://github.com/NVIDIA/Megatron-LM/pull/10675)

### 4. [feat(dsa): Batch-invariant simplified DSA-over-GQA on native FlashInfer path + all-gather CP](https://github.com/NVIDIA/Megatron-LM/pull/10172)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 合入简化版 DSA-over-GQA 的批不变（batch-invariant）实现，在原生 FlashInfer 路径上通过规范化的 tie-breaking 与固定切片稀疏注意力，使 decode、prefill、混合批次及训练在不同 batch size、token 顺序和步骤切分下结果逐位一致，并支持 all-gather CP。

> 批不变性对推理与训练一致性、可复现性以及跨批次调度下的数值稳定性至关重要，是稀疏注意力在大规模训练/推理中可靠部署的关键能力。

证据：[feat(dsa): Batch-invariant simplified DSA-over-GQA on native FlashInfer path + all-gather CP](https://github.com/NVIDIA/Megatron-LM/pull/10172)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] quantization: use CUDA group-quant fast path and fuse bias in block INT8 linear
- **Megatron-LM** · 新功能 — [MFSDP v2] Implement a symmetric-memory uneven RS
- **SGLang** · 新功能 — [Feat] diffusion: Fill the residency warmup record with phases, layer uses and stage timings
- **SGLang** · 性能优化 — [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers
- **SGLang** · 性能优化 — [Perf] [Ascend] hicache: Reuse DeepSeek V4 page slot indices across H2D layers

## DeepSeek 动态

- [3FS] 新功能 · feat(net): backport NIC prefix filter support (#75, #125, #185, #338) — DeepSeek 回移植了 NIC 前缀过滤支持，包括监听 bonding NIC、xgbe 网卡以及自定义 TCP NIC 前缀配置。

完整关键动态（含在途）：[153](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：4 次调用 · 输入 6378 tokens · 输出 1774 tokens · 缓存命中 0 次。
