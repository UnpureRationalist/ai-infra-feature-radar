# Infra Feature Radar

[![Daily Infra Feature Radar](https://github.com/UnpureRationalist/ai-infra-feature-radar/actions/workflows/daily.yml/badge.svg)](https://github.com/UnpureRationalist/ai-infra-feature-radar/actions/workflows/daily.yml)

> 每天追踪 AI Infra 开源项目里值得关注的新 feature、已合入 PR、Release、新项目与论文。

- 站点：https://unpurerationalist.github.io/ai-infra-feature-radar/
- 仓库：https://github.com/UnpureRationalist/ai-infra-feature-radar

独立的每日追踪项目，覆盖：

- [vLLM](https://github.com/vllm-project/vllm)
- [SGLang](https://github.com/sgl-project/sglang)
- [Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
- [TransformerEngine](https://github.com/NVIDIA/TransformerEngine)
- [LMCache](https://github.com/LMCache/LMCache)
- [Mooncake](https://github.com/kvcache-ai/Mooncake)
- [NIXL](https://github.com/ai-dynamo/nixl)
- [PyTorch](https://github.com/pytorch/pytorch)
- [verl](https://github.com/verl-project/verl)
- [Strata](https://github.com/niko1221/strata)：单仓库 track，独立展示 Strata 动态
- [DeepSeek](https://github.com/deepseek-ai)：组织级动态——新开源项目、已有仓库的 PR / Release，以及新论文

## 预览

![首页](docs/preview-index.png)

![日报详情](docs/preview-report.png)

![全部关键动态](docs/preview-all.png)

![本周趋势观察](docs/preview-weekly.png)

> 预览为 2026-12-24 的实际关键动态日报和归档（首页按每页 5 期分页）。日报默认只展示今日必看、值得扫一眼和 track 动态（当前 DeepSeek / Strata）；完整动态与在途 PR 在“全部关键动态”页，自然周主题在“本周趋势观察”页并支持分页归档。

## 为什么单独一个仓库

建议独立于 Paper Radar，而不是塞进 `paper-radar`：

- 数据源不同：这里主要用 GitHub Search API + Releases，再加少量 arXiv 查询追踪 DeepSeek 官方论文；paper-radar 面向 arXiv 全量论文 + HF Daily Papers。
- 数据节奏不同：arXiv 是每天一批公告；GitHub PR 会持续开、改、合入，Release 又不定期。两者的状态去重、限流和重试逻辑完全不同。
- 失败隔离：GitHub API 限流或某个仓库改名，不应该影响论文日报。
- 输出不同：论文需要“相关性 / 新颖性 / 严谨性”评分和全文溯源；这里更需要“feature 信号 / 是否合入 / 改动范围 / 项目优先级”。
- 部署独立：两个仓库各自跑 GitHub Actions、各自发布 Pages，排查和回滚更简单。

可以复用的只是通用的 LLM 缓存、报告渲染和 GitHub Pages 发布方式。先把两个 pipeline 分开，等真正出现第三个、第四个同类追踪器时，再把 LLM cache / client 抽成小的共享库。

## 它每天做什么

报告日期 `D` 覆盖 `D-1` 的完整自然日（默认北京时间）。默认日期按 `window_timezone` 计算，不依赖 GitHub Actions runner 的 UTC 时钟；手动在北京时间凌晨运行也会得到正确的报告日期。

1. 对每个仓库查两类 PR：
   - `created`：窗口内新开的 PR；
   - `merged`：窗口内合入的 PR（包括以前创建、今天合入的）。
2. 拉取窗口内的 GitHub Releases。
3. 对 `deepseek-ai` 组织做组织级追踪：
   - 动态发现新 repo（`created_at` 在窗口内）；
   - 一条 `org:deepseek-ai` Search 查询覆盖组织内所有仓库的新 PR / 合入 PR；
   - 对最近活跃的仓库拉 Release（`release_repo_lookback_days`，默认 30 天）；
   - 排除 `awesome-*`、`profile-data`、`open-infra-index` 等非技术 feature 仓库。
4. 对 DeepSeek 论文做 arXiv 追踪：
   - `au:DeepSeek-AI`：官方集体作者论文；
   - `ti:DeepSeek`：覆盖 `DeepSeek-*` 系列论文（如 DeepSeek-OCR），并用标题规则排除评测/解读类第三方论文。
5. 按 label、标题和正文筛出 feature 信号，丢弃 bugfix / docs / CI / refactor 等噪声（显式 `feature` label 优先）。
6. 给候选打 5 维规则分：Feature 信号、阶段、社区热度、项目优先级、改动范围。
7. 把相关 PR / Release / 论文 / 新仓库聚合成“关键动态”：
   - Release note 中链接的 PR 并入 Release 动态；
   - `Fixes #123` / `Part of #123` 等 linked issue 合并；
   - `[4/N]` 堆叠系列合并；
   - 同一 repo 下的同一模型支持 PR 合并；
8. 给关键动态打重要性（Major / Minor），只把规则分靠前的动态送给 LLM，批量生成中文摘要和 1-5 重要性。
9. 生成：
   - “今日 3 条关键动态”（Major 优先，只展示已落地）；
   - “值得扫一眼”5 条一句话；
   - “DeepSeek / Strata 动态”等 track 区块；
   - “全部关键动态”独立页（包含在途 PR 和完整证据）；
   - “本周趋势观察”周报（按自然周归档，支持分页；当前周随日报更新）。
10. 发布为静态站点，并保留每个条目的 GitHub / arXiv 原始链接。

重复执行时会跳过当天已有日报（见下文“校验与强制重算”）。

## 快速开始

要求：Python 3.9+。

```powershell
pip install -r requirements.txt

# 读取公开仓库需要 GitHub token；建议 fine-grained PAT，只读公开仓库即可。
$env:GITHUB_TOKEN = "github_pat_xxx"

# 可选：配置后才有 LLM 中文摘要和重要性评分。
$env:DEEPSEEK_API_KEY = "sk-xxx"

python -m infra_radar digest --day 2026-12-22
python -m infra_radar publish --out site
```

报告会写到：

```text
reports/YYYY/MM/DD/brief.html        # 今日关键动态（3 + 5 + tracks）
reports/YYYY/MM/DD/all.html          # 全部关键动态与完整证据（含在途 PR）
reports/YYYY/MM/DD/brief.md
reports/YYYY/MM/DD/brief.json
reports/YYYY/MM/DD/updates.json      # 周报趋势聚合用的紧凑关键动态索引
reports/YYYY/MM/DD/meta.json
```

站点会写到 `site/index.html`。

没有 `DEEPSEEK_API_KEY` 时仍然可以运行，只是会降级成规则排序 + PR/Release 描述摘录。

## GitHub token

本地和 Actions 都应该用能读取公开仓库的 token：

- 推荐 **fine-grained PAT**，Repository access 选择公开仓库只读权限即可；
- 或 classic PAT（不需要额外 scope，公开仓库可读）；
- Actions 请把它存成 Secret：`INFRA_RADAR_GH_TOKEN`。

本项目的 GitHub Actions **不能可靠地使用默认的 `GITHUB_TOKEN`** 来读取 vLLM、PyTorch 等其他仓库：默认 token 只对当前工作流所在仓库生效。工作流已经优先读取 `INFRA_RADAR_GH_TOKEN`；不配置时会退回匿名 API，容易触发限流。

未配置 token 时，GitHub 匿名 API 的上限大约是 60 次/小时、Search 10 次/分钟；带上 token 后足够覆盖 10 个仓库 + DeepSeek 组织。

## 常用命令

```powershell
# 只看最新一期（报告日期默认今天，窗口是昨天）
python -m infra_radar digest --lag 0

# 回溯最近 7 天，已有日报会跳过，只补缺失日期
python -m infra_radar backfill --days 7

# 忽略“已有日报”校验，强制重新抓取并生成
python -m infra_radar backfill --days 7 --force

# 不调用 LLM
python -m infra_radar digest --no-llm

# 只生成静态站点
python -m infra_radar publish --out site

# 离线测试
python -m unittest discover -s tests -v
```

常用参数：

- `--day`：报告日期，默认今天；窗口固定为前一天。
- `--lag`：往前推几天。
- `--offline`：只读 `data/cache/github`，不发网络请求。
- `--force`：跳过已有日报校验，并绕过 GitHub 原始响应缓存重新抓取；LLM 内容缓存仍会复用，避免重复烧 token。
- `--no-llm`：只用规则和摘录。
- `--top`：本次送 LLM 的最大候选数。

## 校验与强制重算

`digest` 在请求 GitHub 之前先检查 `reports/<date>/brief.html` 和 `meta.json`：

- 已有报告，且已经使用非 heuristic 的 LLM 模型：直接跳过。
- 已有报告但之前没有 LLM，而当前有 LLM：自动重生成，用于升级摘要。
- 没有 LLM 可用时：已有报告无论怎么生成都视为完成。
- `--force`：绕过以上校验，同时重新抓取 GitHub；适合改了权重、prompt 或 repo 列表之后重算。

Actions 手动触发时可以填 `days` 和勾选 `force`。

## 配置

主要看 `config.yaml`。

### 关注项目

```yaml
sources:
  github:
    repos:
      - full_name: "vllm-project/vllm"
        label: "vLLM"
        priority: 1.00
```

`priority` 是 0-1 的相对权重，进入规则分。加项目只要加一段即可；已预留 TensorRT-LLM、DeepSpeed、FlashAttention、Triton、Ray 的注释示例。

单仓库也可以拥有独立 track：在 repo 条目里补 `track`，日报会多一个对应的动态区块。当前 Strata 就是这样：

```yaml
- full_name: "Niko1221/Strata"
  label: "Strata"
  priority: 0.90
  track: "Strata"
```

### 组织级追踪（DeepSeek）

```yaml
sources:
  github:
    orgs:
      - org: "deepseek-ai"
        label: "DeepSeek"
        priority: 0.95
        include_prs: true
        include_releases: true
        include_new_repos: true
        exclude_repo_patterns:
          - "awesome-*"
          - "profile-data"
          - "open-infra-index"
        release_repo_lookback_days: 30
        max_repo_pages: 5
```

- 新 repo：组织仓库列表里 `created_at` 落在窗口内，默认会进入报告。
- PR：用一条 `org:deepseek-ai` 的 GitHub Search 查询覆盖组织内所有仓库，不需要逐个仓库调用。
- Release：默认只为最近 `release_repo_lookback_days` 天有 push 的仓库调用 Release API，避免每天请求 40+ 个仓库；设成 `0` 可以扫描全部仓库。
- `awesome-*` 这类社区列表默认排除，不把它们的新增条目当技术 feature。

### 论文追踪

```yaml
sources:
  arxiv:
    enabled: true
    queries:
      - id: "deepseek-official"
        query: "au:DeepSeek-AI"
        track: "DeepSeek"
        label: "DeepSeek"
        priority: 0.95
        title_filter: false
      - id: "deepseek-series"
        query: "ti:DeepSeek"
        track: "DeepSeek"
        label: "DeepSeek"
        priority: 0.85
        title_filter: true
```

- `au:DeepSeek-AI` 对应 DeepSeek 的官方集体作者论文；
- `ti:DeepSeek` 覆盖 `DeepSeek-*` 系列论文（例如 DeepSeek-OCR），并应用 `title_include_patterns` / `title_exclude_patterns`，排除常见的第三方评测、部署、解读论文；
- 两个查询按 arXiv ID 去重，官方查询优先；
- 论文窗口按 `published` 时间过滤，不使用 `updated`，避免旧论文改版本被反复推送；
- 论文以 `paper` 关键动态进入日报和“全部关键动态”。

### 什么算 feature

三层信号：

1. **显式 feature label**：`feature` / `enhancement` 等直接入选，优先于排除规则。
2. **排除 label**：没有显式 feature label 时，`bug` / `docs` / `ci` / `refactor` / `tests` 等直接排除；复合标签如 `ci/build` 也能识别。
3. **性能 label**：只有标题不是 bug/docs/test 时，`performance` / `perf` / `optimization` 才算 feature。
4. **标题 / 正文模式**：`feat:`, `Add support`, `Support ...`, `Introduce ...`, `This PR adds ...` 等。

Release 默认全部保留；预发布版本会降权。标题命中 `nightly / dev / canary` 的每日构建默认跳过（`filters.skip_nightly_releases: true`），避免一个项目一天冒出多条 “Nightly ...”。如果连 Release Candidate 也不想看，可以配置 `include_prereleases: false`。

如果某个项目的标签体系比较特殊，优先补充 `filters.feature_labels`、`filters.feature_title_patterns` 或 `filters.exclude_title_patterns`，不要改代码。

### 打分

规则分：

```text
heuristic = 0.25 * feature
          + 0.25 * stage
          + 0.15 * engagement
          + 0.15 * priority
          + 0.20 * scope
```

- `feature`：label / 标题 / 正文的 feature 信号强度；
- `stage`：已合入 / 新开源项目 / Release 最高，论文次之，新 PR 再次，Draft 更低；
- `engagement`：评论和 reaction 的对数缩放；
- `priority`：项目在 `repos` 里的相对优先级；
- `scope`：additions / deletions / changed_files，来自对 Top N 候选的 PR 详情补全；未知时降级。

上面的规则分先作用在 PR / Release / 论文这些证据上；关键动态的规则分再取成员最高分，并对多 PR / Release / 新项目 / 论文加一个小幅聚合加成。

有 LLM 时：

```text
final = (1 - alpha) * heuristic + alpha * (importance / 5)
alpha = scoring.llm_blend_alpha
```

LLM 现在按“关键动态”级别处理，最多 18 条：

- 规则分靠前的已落地动态 12 条；
- 规则分靠前的在途动态 3 条；
- 每个 track（DeepSeek / Strata）额外保底 3 条；
- 每批 4 条，单次最多 8 次调用。

LLM 输出的是整个动态的中文摘要、为什么值得看和 1-5 重要性；同一动态内的多个 PR 作为证据一起输入。结果按“模型 + prompt 版本 + 成员内容哈希”缓存在 `data/cache/llm`。

## 一天里为什么有这几个区域

- **今日必看**：3 条已落地的 Major 关键动态；不够 3 条时用已落地动态补齐。
- **值得扫一眼**：接下来 5 条已落地动态，支持快速浏览。
- **DeepSeek / Strata 动态**：DeepSeek 是组织级 track（新项目 / 论文 / Release / PR），Strata 是单仓库 track；每个 track 最多 3 条。
- **全部关键动态**：独立页面，包含所有动态（已落地 + 在途 PR）和每条动态的 PR / Release / 论文证据，可按项目 / 状态 / 标题筛选。
- **本周趋势观察**：站点 `/weekly/index.html`，按自然周（周一至周日，按日报日期）聚合 `updates.json`。第 1 页是当前周，`/weekly/page/2/index.html` 是上一周，之后每周新增一页；当前周会随日报更新，历史周报保留。

日报默认不展示在途 PR；在途 PR 放在“全部关键动态”页面。页面不展示评分条、labels、评论数等审计字段，这些信息保留在证据和完整页面中。趋势主题目前是“topic 出现次数”的聚合，不是语义预测。

## GitHub Actions 部署

1. 创建仓库，例如 `ai-infra-feature-radar`，推送到 `main`。
2. 在仓库 **Settings → Secrets and variables → Actions** 添加：
   - `INFRA_RADAR_GH_TOKEN`：能读公开仓库的 token；
   - `DEEPSEEK_API_KEY`：可选。
3. **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。
4. 首次可以手动 Run workflow；输入 `days`（1 或 7）和 `force`。

工作流：

- 每天北京时间 10:00 跑一次；
- push 到 `main` 且改动代码/配置时也会跑；
- 跑测试 → digest → 发布 `site/` → commit 报告 → 部署 Pages；
- 报告提交带 `[skip ci]`，避免自己触发自己。

默认站点地址（按仓库名替换）：

```text
https://<你的用户名>.github.io/<仓库名>/
```

## 目录结构

```text
infra_radar/
  config.py         配置合并、环境变量
  timeutil.py       北京时间窗口、GitHub 时间过滤
  github.py         GitHub REST client、缓存、限流、重试
  fetch_github.py   PR/Release/组织/新项目 归一化、去重、feature 过滤、详情补全
  fetch_arxiv.py    DeepSeek 官方/系列论文追踪、arXiv XML 解析
  classify.py       feature 信号、排除规则、话题标签、正文清洗
  scoring.py        规则分（作用在 PR/Release/论文证据上）
  key_updates.py    关键动态聚合、Major/Minor、日报预算、LLM 候选选择
  update_summarize.py 关键动态级 LLM 摘要 + importance + 缓存
  summarize.py      旧版 PR 级摘要（保留兼容）
  pipeline.py       fetch → filter → enrich → key updates → LLM → report
  report.py         关键动态日报 / 全部关键动态 / meta
  site.py           GitHub Pages 站点与分页
  templates/        日报、全部关键动态、首页模板
  static/           favicon、回到顶部脚本
tests/
  test_core.py      离线单测（mock GitHub）
config.yaml
```

## 已知边界

- GitHub Search API 每个查询最多返回 1000 条；`max_search_pages` 默认 10 页，超过会截断并记录日志。
- “feature”本质上是规则判断。项目的标签体系变化后，可能漏掉或误收；所有结果都保留原始链接，便于人工核对。
- 关键动态的聚合适配规则：Release 链接、linked issue、`[N/M]` 系列、同 repo 同模型支持。没有明显关联的 PR 仍是独立动态；可能有些语义相关但规则没识别出来的 PR 不会合并。
- 日报只展示已落地的 Major 优先动态；在途 PR 不进入日报，但仍在“全部关键动态”页面中。
- 同一 PR 可能在“在途”和“已合入”两个阶段都出现；已关闭未合入的 PR 会被丢弃。
- DeepSeek 组织 Release 默认只扫描最近 30 天有 push 的仓库；如果某个老仓库只发 Release 没有代码 push，可能被漏掉。把 `release_repo_lookback_days` 设为 `0` 可以扫描全部组织仓库，但 API 请求会更多。
- DeepSeek 论文的第二条查询是标题规则，不等于“官方认证”；`au:DeepSeek-AI` 的论文可信度更高。标题不以 `DeepSeek` 开头且没有集体作者的论文（例如某些以模型别名命名的论文）可能漏掉。所有论文都保留 arXiv 链接。
- LLM 摘要只基于标题、label、正文和改动统计；不会读取完整 diff 或 CI 日志。
- LLM 的 importance 不是权威判断，只是帮助排序的额外信号。

## 后续可以加

- 更细的周报趋势：目前按自然周内 topics 计数，后续可做跨项目主题摘要；
- 月报聚合；
- RFC / Design issue 追踪（如 `label:RFC`、`label:design`）；
- 按项目和话题的订阅过滤；
- 对某个 PR 的评论区做增量追踪；
- 把“以前提过但一直没合”的高价值 PR 单独列出。
