# 2026-12-18 · Infra Feature Radar · 今日关键动态

> 追踪窗口：2026-12-17 00:00 – 2026-12-18 00:00（Asia/Shanghai）
> 关键动态 196 条（已落地 54 / 在途 142）· 今日必看 3 条 · 值得扫一眼 5 条

## 今日必看

### 1. [backend: Add an nvCOMP backend for lossless GPU compression](https://github.com/ai-dynamo/nixl/pull/2819)
`NIXL` · 新功能 · 已落地

NIXL 新增 nvCOMP 后端，支持在同一 CUDA 设备缓冲区之间进行无损 ANS GPU 内存压缩与解压，并包含编码器、解码器、后端注册及 CUDA 13 wheel 打包。

> 为 GPU 间/同设备数据传输提供显式压缩路径，可降低带宽占用，对分布式推理与 KV 传输等负载有直接价值。

证据：[backend: Add an nvCOMP backend for lossless GPU compression](https://github.com/ai-dynamo/nixl/pull/2819)

### 2. [[Feat] Step5: Add multi-layer MTP speculative decoding](https://github.com/sgl-project/sglang/pull/56992)
`SGLang` · 新功能 · 已落地

SGLang 为 stepfun-ai/Step-5-Preview 新增多层 MTP 投机解码支持，使用其 92-94 层三个 MTP 层以多层 EAGLE 方式运行。

> 扩展了投机解码对多 MTP 层模型的支持，有助于提升该模型推理吞吐，是模型支持与推理优化的重要更新。

证据：[[Feat] Step5: Add multi-layer MTP speculative decoding](https://github.com/sgl-project/sglang/pull/56992)

### 5. [[Feat] Live_update: Live update interface](https://github.com/sgl-project/sglang/pull/56515)
`SGLang` · 新功能 · 已落地

SGLang 新增 Live_update 接口，支持在不重启引擎、不重新加载权重的情况下更新运行时 Python 代码，并处理 CUDA graph 失效问题。

> 显著缩短大模型推理引擎的编辑-测试周期，对开发调试和在线迭代运行时逻辑很有价值。

证据：[[Feat] Live_update: Live update interface](https://github.com/sgl-project/sglang/pull/56515)

## 值得扫一眼

- **SGLang** · 性能优化 — [Perf] fla: Reuse u in-place for v_new and free intermediates early in GDN/KDA chunk forward
- **vLLM** · 性能优化 — [Perf][Attention] Optimize Triton unified attention for head_dim=512 and sliding-window decode
- **SGLang** · 新功能 — [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph
- **SGLang** · 性能优化 — [Perf] multimodal/glm4v: Skip redundant tokenization and unused mRoPE
- **vLLM** · 性能优化 — [Core] Send new requests' block IDs to workers as int32 arrays

## DeepSeek 动态

- [deepseek-harness] Release · v0.3.0-rc.4 — DeepSeek 发布 deepseek-harness v0.3.0-rc.4，改进了 Bash 工具的参数兼容性，执行命令时可省略 description 参数直接运行。
- [DeepEP] 新功能 · [HybridEP] Support packed MN-major MXFP8 scales in low-latency dispatch — DeepSeek HybridEP 的低延迟 dispatch 新增对打包 MN-major MXFP8 scale 的支持，通过优化 MXFP8 scale 拷贝并在接收端直接产出该布局，省去首个专家 GEMM 前的转换内核。
- [TileKernels] 基础设施 · mhc: optimize Ascend Sinkhorn with register-resident SoA layout and adaptive tiling — DeepSeek 提交 PR 优化 Ascend 上的 mhc_sinkhorn 前向/反向 kernel，用寄存器驻留的 token 并行 SoA 布局、共享编译期宏抽象和基于 UB 预算的自适应 token_block_size 选择，替换原有的 packed-AoS 寄存器内归约实现。

完整关键动态（含在途）：[196](all.html)

---

本页只展示今日阅读重点；全部证据与在途动态在完整页面。

本次 LLM 用量：5 次调用 · 输入 6000 tokens · 输出 2001 tokens · 缓存命中 0 次。
