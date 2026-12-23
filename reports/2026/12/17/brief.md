# 2026-12-17 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-16 00:00 – 2026-12-17 00:00（Asia/Shanghai）
> 关键动态 187 条（已落地 46 / 在途 141）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [[PEFT 1] Add native LoRA modules and training integration](https://github.com/NVIDIA/Megatron-LM/pull/9765)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 合入原生 LoRA 模块与训练集成（PEFT 1），将可复用 LoRA 适配器、投影包装、分片、专家梯度同步和权重合并移入 Core 与 MLM 训练；同时新增 Muse Spark Open 原生预训练配方，并提交 Inkling 2 Small、Qwen3.5-VL 和 Muse 的多模态 SFT/预训练配方。

> 原生 PEFT 与多模型多模态配方让 Megatron-LM 能直接支持参数高效微调和 VLM 训练，减少对 Bridge 的依赖，对大规模训练流水线集成有实际价值。

证据：[[PEFT 1] Add native LoRA modules and training integration](https://github.com/NVIDIA/Megatron-LM/pull/9765)；[[recipes] Add Muse Spark Open native pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10430)；[[recipes] Add the Inkling 2 Small image-text SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10731)；[[recipes] Add Qwen3.5-VL native SFT and mock-data pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10760)；[[recipes] Add Muse image-text SFT and pretraining recipes](https://github.com/NVIDIA/Megatron-LM/pull/10762)；[[recipes] Add Gemma 4 VL 26B-A4B native SFT recipe](https://github.com/NVIDIA/Megatron-LM/pull/10732)

### 2. [[Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892)
`SGLang` · 新功能 · 已落地

SGLang 在 NPU arch35 上为 attention 增加 FP8 稀疏 KV offload 支持，采用 656 字节打包 KV 行用于常驻存储、主机卸载及 prefill/decode 传输，并将量化 LIM 与 CopySFA 接入共享 decode 路径。

> KV 缓存卸载与 FP8 压缩直接关系到长上下文推理的显存占用和吞吐，是 NPU 推理部署的重要优化。

证据：[[Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892)

### 3. [Support canonical cuDNN grouped MLP with GTP and Megatron FSDP](https://github.com/NVIDIA/Megatron-LM/pull/9340)
`Megatron-LM` · 新功能 · 已落地

Megatron-LM 支持在 GTP 和 Megatron FSDP 下使用 canonical cuDNN grouped MLP，将融合 cuDNN grouped SwiGLU 接入 routed、shared 和 dense MLP 路径，并保持参数、FP32 主权重和优化器状态为常规布局。

> 在保留分组 GEMM 融合的同时维持标准权重布局，可降低 MoE/MLP 训练与 FSDP 集成的复杂度，对大规模训练性能与兼容性都有意义。

证据：[Support canonical cuDNN grouped MLP with GTP and Megatron FSDP](https://github.com/NVIDIA/Megatron-LM/pull/9340)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] moe: Load fused expert tensors in one copy
- **SGLang** · 性能优化 — [Perf] [NVIDIA] qwen4: Port the SM120 single-request stack from the qwen4 branch
- **Megatron-LM** · 新功能 — Add batch-invariant GDN and GDP training and inference
- **TransformerEngine** · 新功能 — [Common] Enable EP with FP32/FP16 payload dtypes
- **SGLang** · 性能优化 — [Perf] [NVIDIA] mhc: Add SM103a early-PDL post-combine-norm decode kernel

## DeepSeek 动态

- [deepseek-harness] Release · v0.3.0-rc.3 — DeepSeek 发布 v0.3.0-rc.3，默认启用自动电脑操作（CUA）插件，优化投屏预览与虚拟指针显示，并修复聊天模式工具注入及 macOS/Windows 上 CUA 的若干问题。
- [DeepEP-Ascend] 新功能 · feat(comm): support L0 EID mesh topology and HCCL UBMEM fallback — DeepEP-Ascend 新增对仅暴露 scale-up net_layer 0 的 Ascend 950 全互联平台的 L0 EID mesh 拓扑支持，并为 HCCL UBMEM 链路探测提供回退路径，修复主机侧初始化失败问题。
- [FlashMLA] 新功能 · [Ascend] Support 28-core devices in sparse attention — 昇腾稀疏注意力启动器不再硬编码 32 个 AI 核，改为使用主机上报的可用核数并按 head-split 组启动，从而支持 28 核设备。

完整关键动态（含在途）：[187](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6706 tokens · 输出 2143 tokens · 缓存命中 0 次。
