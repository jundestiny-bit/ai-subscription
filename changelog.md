# 📝 订阅制专题变更记录（Changelog）

> 本页仅记录**订阅制 Coding Plan 与编程工具**在每期复核时真实发生变化的数据，并标注复核时间。历史完整变动见 [deals-and-risks.md](./docs/deals-and-risks.md#5-历史缩水与变更记录年付前必查)。

---

## 2026-12-06 复核

> 本轮为重点官网可见数据增量复核，不是全库重新实测。OpenKodo 公开接口读取失败，12/05 真实扣费与价目快照继续保留。

| 平台 | 来源 | 本轮新增或纠偏 | 影响 |
| :--- | :--- | :--- | :--- |
| OpenKodo | [Pricing](https://openkodo.dev/pricing) · [Billing](https://openkodo.dev/docs/billing) · [Models](https://openkodo.dev/models) · [Getting started](https://openkodo.dev/docs/getting-started) | Pro API Key 公开规格 20（旧 6）；Max $99/月仍标 Coming soon，公开规格 20 Key/100 并发/5h $250/周 $500，Billing 年付 $990。Go 目录展示 11 款，Haiku 5.5 在 Pricing 标 soon、Billing 称包含；M4 展示 $15/$10 冲突。总目录 40（16 chat+24 video）；欢迎额度文档亦冲突 | 不再断言取消单模型硬上限；实际权限、倍率、体验金及 Max 结账待核；维持暂不评分 |
| OpenDesign | [Pricing](https://open-design.ai/pricing/) | Motion Week：DS Flash 1017 全日谷价一周，四档每周等效 $60/$80/$180/$300，不是额外赠金；起止未见。Coding 表 14 款加一活动行、旗舰页 22+；首月 8 折、年付卡面 7 折（$84/$168/$840/$1680），续费价待核 | 区分黑五结束与当前活动；保留共享额度及窗口 |
| CodingPass | [Pricing](https://codingpass.ai/pricing) · [Models](https://codingpass.ai/models) | 官网 Go/Plus/Pro 12/19/24 款，价格及 2/4/10 并发不变；12/25 前持续订阅锁定早鸟价，12/26 新用户 Go $20、Plus $40，Plus 涨幅 33.3% | 修正套餐款数及涨幅；目录总数仍 24 |
| OpenCode Go / Atlas Cloud | [OpenCode](https://opencode.ai/console/go) · [Atlas](https://www.atlascloud.ai/coding-plan) | 官网仍列 31/17 款；OpenCode $10/$40、Atlas Starter/Lite $10/$20、Qwen3.8 Max 3.960/11.880 保持 | 未发现所核字段有新变动 |
| DeepAI | [Pricing](https://deepai.com/pricing) | 标准年付省 25%（75 折），Pro $89.99/年、Mega $269.99、Giga $899.99，黑五码未展示 | 修正旧 8 折说法，价格不变 |

---

## 2026-12-05 复核

> 覆盖：OpenKodo `12/05 09:48` 真实 API 扣费倍率与真实单价实测 · OpenDesign 黑五窗口结束确认 · OpenCode Go 32 款保持 · **`12/05` 全网增量复核（OpenKodo 38→40 · OpenCode 31 · CodingPass 27→24 · Atlas qwen 调价）**

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo 真实倍率实测** | `2026-12-05 09:48`（API 实测 + `12/04 16:54Z` 接口 `38` 款） | **修复「阴阳账单」**（`X-OpenKodo-Credits-Used-Micros` 与 `Remaining-Micros` 实扣差额 `1.00×` 一致）；实测服务端最新分组倍率：**GPT-6.2/6.1 `3.28×–3.33×`**（真实 `Astra $3.70/$18.50`、`Sol $0.93/$4.63`，约常规 4.6 折）、**`Flash Eco` `2.38×`**（真实 `$0.57/$2.29`）、`GLM-5.3-FlashX` **`1.23×`**、`GLM-5.3-Flash` `~1.00×`、`MiniMax-M4` **`~0.92×`**；`DS 1017`（`0.48×`）与 `hy4-flash`（`0.55×`）实测触发谷时半价；Go 档仍返回 `HTTP 403` 锁死 Claude | 真实计费链路透明化，GPT-6.2 实际约 4.6 折；`Flash Eco` 仍比 `1017` 贵 4 倍；维持画中线暂不评分 |
| **OpenDesign / OpenCode Go** | `2026-12-05` 官网实采 | OpenDesign `blackFridayEnd` 已清空为 `""`（黑五窗口正式结束）；OpenCode Go 保持 `32` 款 | 移出 OpenDesign 黑五倒计时 |
| **OpenKodo（38 → 40 款）** | `2026-12-05` `api.openkodo.dev/api/public/plans` 重新拉取 | **回归 `claude-haiku-5-5`（`$0.1/$0.5`）**、**新增 `gpt-6-luna`（`$0.0139/$0.0694`）** → 聊天 `14 → 16` 款；**新增视频 `HappyHorse 1.1`（i2v/r2v/t2v 各 `$0.18/$0.72`）与 `MiniMax-H3`（`Highspeed`/`Max`）共 6 款** → 视频 `18 → 24` 款；总目录 `38 → 40` | 聊天覆盖更全（含 Haiku + Luna）；高频变动延续，维持画中线暂不参与评分 |
| **OpenCode Go（实采 31 款）** | `2026-12-05` `opencode.ai/console/go` 实采 | 目录现 **31 款**：**新增 `GLM-5.4`**（`New`，Go `$15/$60`、5h `198/792`）与 **`MiniMax M4`**（`New`，`790/3,160`）；**`Kimi K3.1 Pro` 月额度由 `$15/$60` 修正为 `$60/$120`**（5h `147/588 → 588/1,180`） | 主力 GLM 系列补齐 5.4；K3.1 Pro 额度口径修正 |
| **CodingPass（27 → 24 款）** | `2026-12-05` `codingpass.ai/models` 实采 | **`Gemini 3.8 Flash` / `Gemini 4 Argon` / `Gemini 4 Carbon` 三款已下架**；**`DeepSeek V4.1 Flash 1017` Plus 月额度由 `$125 (7,060/5h)` 上调为 `$125 (17,700/5h)`**；Go/Plus/Pro 价格（早鸟 `12/25` 截止）与并发（2/4/10）不变 | Gemini 线收缩；DS 1017 Plus 额度翻倍 |
| **Atlas Cloud（qwen3.8-max 调价）** | `2026-12-05` `atlascloud.ai/coding-plan` 实采 | **`qwen/qwen3.8-max` 由 `1.19/5.94`（省 40%）调为 `3.96/11.88`**（cache 写 `4.95`/读 `0.5`，省 40% 不变）；`Doubao Seed 2.1 Turbo` 补录 `1.19/5.94`；其余 15 款倍率不变；套餐 Starter `$10`/Lite `$20` 不变 | Qwen 主力档价格上调，杠杆下降 |
| **OpenDesign（编码模型扩充）** | `2026-12-05` `open-design.ai/pricing` 实采 | 编码计划新增 **`MiniMax M4`**（`$60/$80/$180/$300`）与 **`Hunyuan 4 Flash`**；旗舰池新增 **`GPT-6.2 Astra`/`GPT-6.2 Sol`**、**`Gemini 4 Carbon`**、**`Hunyuan 4 Flash`** → 旗舰池 `18 → 22` 款；年付 `Go $7/Plus $14/Pro $70/Max $140`（首年 8 折、次年原价）不变 | 旗舰 Claude/GPT/Gemini 覆盖更全；黑五已结束 |
| **DeepAI 黑五下线 & 定价** | `2026-12-05` `deepai.com/pricing` 实采 | `BLACKFRIDAY` 码已下线（`data-ends` 字段消失）；Pro **月付 `$9.99` / 年付 `$7.50`（年付 `$89.99`）**、Mega 月付 `$29.99`（年付 `$22.50`）、Giga 月付 `$99.99`（年付 `$75`） | 黑五结束后回归标准年付 8 折口径 |

---

## 2026-12-04 复核

> 覆盖：OpenKodo 接口 `12/04 00:12Z` 调回 `39` 款（新增 `MiniMax-M4` / 下架 `Fable 5.2`）· OpenCode Go 回升 `32` 款 · DeepAI 黑五到期结转

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **全景背景核查补充 & OpenDesign 实体确认** | `2026-12-04 12:00` | 核实并补充 **OpenDesign** 主体为 `Powerformer, Inc.`（上海团队，创始人黄巍 Tom Huang，金沙江/高瓴投资，同系 Refly.ai），6 维得分由 `84` 升至 **`87 / 4.4★`**；补充 **OpenKodo** V2EX `@yunna11` 认领及火山引擎/AWS 渠道；在 `docs/coding-plans.md` 新增第六节 **9 家扩展生态 API 网关与算力背景核查总表**（Cindy、OpenGateway、Infron AI、OpenScale、Token Harbor、DeepRelay、MartLLM、Numes AI、Fortytwo）与风控 3 条启示 | 实体背书与风控边界进一步明晰 |
| **OpenKodo（32 → 39 款）** | `2026-12-04T00:12:47Z`（`api.openkodo.dev/api/public/plans`） | 新增 **`MiniMax-M4`**（聊天，`$0.80/$3.10`）、`dreamina-seedance-2-5-260628` 与 `MiniMax-H3`（3 款）/ `happyhorse-1.1`（3 款）视频模型；**下架 `claude-fable-5-2`**（Claude 仅剩 `Opus 5.5` / `Sonnet 5.5` 且仍限 `pro`/`max`） | 高频变动延续，维持**画中线暂不参与评分**与官网核实警示 |
| **OpenCode Go（29 → 32 款）** | `2026-12-04` 官网实采（`opencode.ai/console/go`） | 官网目录回升至 **32 款** | 仍为透明开源主力之一 |
| **DeepAI** | `2026-12-04 07:59`（北京） | `BLACKFRIDAY` 30% off 窗口（`2026-12-03T23:59:00Z`）已到期 | 移出活跃优惠窗口 |

---

## 2026-12-03 复核

> 覆盖：OpenKodo 接口 `12/03 00:13Z` 大幅调价与 Claude 回归 · OpenCode Go `12/03` 目录 `31 → 29` · 同步 `ai_event` PR #8（AWS Kiro / OpenDesign Go 5h/7d 窗口）

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo 高频变动预警 & 暂不参与评分** | `2026-12-03 23:11` | 在 `README.md`、`docs/coding-plans.md`、`openkodo-models.md` 醒目标注 **OpenKodo 近期调整频繁，数据可能不准，请在官网核实最新数据**；同时在 `README.md` 红黑榜、Mermaid 决策树及 `assets/coding-plan-scores.svg` 五维图中对 OpenKodo **画上中线（`~~89 / 4.5★~~`），标注「暂不参与评分」** | 避免高频变动导致评分失真，提醒订阅前以官网实时页面为准 |
| **排版重构 & 五维图看板接入** | `2026-12-03 15:05`（同步 `ai_event` `03:05Z` 复核） | `README.md`、`docs/coding-plans.md` 与 `docs/deals-and-risks.md` 全面升级为「核心速报精简 + `<details>` 技术细节折叠 + 看板承接」排版；引入 `assets/coding-plan-scores.svg` 五维评分象限图；折叠补录 `ai_event` 于 `12/03 02:44Z/03:05Z` 测得的 OpenKodo API 32 款（14 chat + 18 video）vs 官网 36 行差异 | 首页与正文信息密度大幅优化，多轮接口差异留档可追溯 |
| **OpenKodo 暗倍率揭露 & 评分重审** | `2026-12-03`（源码 `index-DucM56XJ.js` + `api/public/plans`） | **揭露隐藏 `credit_multiplier` 暗倍率**：MiniMax `1.0×`、Claude `1.2×`、DeepSeek/GLM-5.2 `1.4×`、GLM-5.3/混元 `1.5×`、`deepseek-v4.1-flash-economy` 高达 **`3.2×`**（有效 `$0.768/$3.072`，反超 `1017`）、GPT-6.2/6.1 为 **`4.3×`**（基准已按 `1/7.2` 换算）；同步在 `openkodo-models.md`、`coding-plans.md` 与 `models-matrix.md` 标明有效单价。结合并发（`20–40` vs `2–4`）、5h 窗口（`$50` vs `$33.33`）与钱包兜底，**OpenKodo 升至 `89 / 4.5★`**、**CodingPass 下调至 `83 / 4.2★`**，红黑榜与 Mermaid 决策树同步重排 | 避免按宣传「1:1」误判成本，并体现 OpenKodo Pro 对 CodingPass Plus 的综合反超 |
| **OpenKodo（37 → 36 款 + 取消单模型上限）** | `2026-12-03T00:13:21Z`（接口 + `openkodo.dev/pricing`） | **正式取消单模型上限**（`with no per-model ceiling`，所有模型共享总池）并新增 **Max `$99/月`（1,250 credits）**；**Claude Fable 5.2（`$8/$40`）、Opus 5.5（`$4/$20`）、Sonnet 5.5（`$2/$10`）与 `deepseek-v4.1-flash-economy`（`$0.24/$0.96`）回归**；GPT 8→3 款且大幅降价（`gpt-6.2-astra` `$1.11/$5.56`、`gpt-6.2-sol` `$0.28/$1.39`、`gpt-6.1-terra` `$0.14/$0.69`）；`hy4` 降为 `$0.8333/$2.50`、`hy4-flash` 降为 `$0.0694/$0.2778` | 旗舰 Claude/GPT 不再被 `$10/$17` 卡死 |
| **OpenCode Go（31 → 29 款）** | `2026-12-03` 官网实采（`opencode.ai/console/go`） | 在售列表移除 `GLM-5.2` 与 `Kimi K2.7 Code`；`Gemini 4 Argon` 限额由 `$30/$120` 下调为 **`$15/$60`**（5h `142`/`566`）；`Beam` 改为 `Contributor New` | **仍有单模型上限**；仍保留 `GLM-5.3` `$200/$400` 主力与 `Kimi K3 / K3.1 Pro` |
| **OpenDesign Go & AWS Kiro** | `2026-12-02` `ai_event` PR #8 同步 | OpenDesign Go 明确受 **5 小时与 7 天**双窗口限制（Flash 1017 最高 `$10/5h`、`$30/7d`；Flash Eco `$18/5h`、`$55/7d`）；**AWS Kiro** 补录永久免费 `50 credits/月` 及首升 Pro 赠 `500 trial credits` | 短时高并发需留意 OpenDesign Go 5h 上限；AWS Kiro 成为 Amazon Q IDE 停新注册后明确承接方案 |

---

## 2026-12-02 复核

> 覆盖：OpenKodo 接口 `2026-12-01T17:09:29Z` 目录精简实测 · 编程工具口径纠偏（PR #1~#3）· `12/02` 官网实时核验

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（68 → 37 款，-31）** | `2026-12-01T17:09:29Z`（`api.openkodo.dev/api/public/plans`） | **在售总数 68 → 37**：聊天 `29 → 19`（下架全部 5 款 Qwen、全部 3 款 Kimi、`deepseek-v4.1-flash-economy`、`MiniMax-M3.1-Flash`）；图像 `4 → 0`、嵌入 `2 → 0`（全部下架）；视频 `33 → 18`（下架 Seedance 4 款、HappyHorse 7 款、MiniMax-H3 4 款）。`glm-5.3-flashx`（`16:06:10Z`）涨价至 **`0.3944 / 1.3803`**（cache 读 `0.1124`）；单模型月上限由 8 档缩为 6 档（取消 `$33 / $22` 档）；[官方新手指南](https://openkodo.dev/docs/getting-started)明确新账号不再赠送体验额度 | 不再适合 Qwen / Kimi / 图像 / 嵌入需求；无免费体验金；Go 20 / Pro 40 并发不变 |
| **Grok Build（原 Cursor）** | `2026-11-30` 官宣（PR #3 同步） | 品牌统一为 **Grok Build**；**12/07 起** GitHub/Slack/Linear/Jira 等集成提及由 `@Cursor` 改用 `@Build`，CLI/API `agent` 保持可用 | 自动化流水线与 Bot 触发规则需在 12/07 前完成切换 |
| **Amazon Q Developer** | `2026-12-01` PR #3 同步 | 解除「停售传闻」待核：非整体停售，而是**分功能生命周期**——IDE 插件 `2026-05-15` 停新注册、`2027-04-30` 停支持；GitHub App `2026-11-18` 停新安装、`2027-01-30` 停支持 | 新团队勿再将 Amazon Q IDE 插件列为首选，编程助手首选调为 **Cline / Kiro** |
| **OpenCode Go** | `2026-12-01` PR #3 + `12/02` 官网实测 | OpenCode Console 免费模型**仅限 OpenCode 客户端**（外部调用返回 `403`）；`opencode.ai/console/go` 仍未渲染 Gemini 4 Argon 50% off | 免费兜底不可当作通用 API 中转 |
| **DeepAI / OpenDesign** | `2026-12-02` 官网实时核验 | `deepai.com/pricing` 仍保留 `BLACKFRIDAY`（`data-ends=2026-12-03T23:59:00Z`，北京 `12/04 07:59` 截止）；`open-design.ai/pricing` 仍保留 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00` | 明日为 DeepAI 最后窗口；OpenDesign 可见文案仍待核 |
| **评分体系与决策树升级** | `2026-12-02`（自研 5 维度评分） | 建立 5 维度 100 分制评分体系（杠杆性价比 30% / 透明度 20% / 稳定性 20% / 模型覆盖 15% / 生态隐私 15%），完成全部 13 家订阅服务商定级（S/A/B/白嫖/避坑）；同步更新 10 秒决策树，纳入 Synthetic/Chutes/NanoGPT/Kilo Pass 并修正 OpenKodo 37 款与 OpenCode 客户端限制口径 | 评分与选型链路完整覆盖全库 13 家订阅方案 |
| **全网增补 4 家新兴订阅** | `2026-12-02` 全网检索 + 官网核验 | 新增 **Synthetic**（Go `$9` / Standard `$30` 官网实采）、**Kilo Pass**（`$19/$49/$199`，续订最高赠 40–50%，收 5% 手续费）、**NanoGPT Pro**（`$12/月` 含 60M/周开源池）、**Chutes.ai**（Plus `$10` / Pro `$20` TEE 隐私推理） | 补齐海外隐私 / 无速限 / 周大流量开源订阅拼图 |
| **与主库 ai_event 双向对齐** | `2026-12-02`（[ai_event](https://github.com/jundestiny-bit/ai_event) 回写） | 主库已同步接入本库 5 维度 100 分制评分体系、13 家订阅与 10 秒决策树；本库同步回写 **AWS Kiro**（50 credits 免费 + Pro `$20`–Power `$200` + 首升 Pro 赠当月剩余免费与 500 trial credits）、**TypingMind**（BYOK 买断 50% off / `BLACKFRIDAY2026` 6 折约 `$79`）、**OpenDesign Go** 5h/7d 用量窗口（PR #7）及 OpenKodo `2026-12-01T23:15:44Z` 时间戳 | 两库数据、评分体系与选型结论保持 100% 一致 |

---

## 2026-12-01 复核 & 专题建库

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo** | `2026-11-30T16:34:16Z`（`api.openkodo.dev/api/public/plans`） | **Pro 并发 `20 → 40`**（Go 保持 20；`requests_per_5h` Go 70k / Pro 140k、`RPM` 150 / 300）；`deepseek-v4.1-flash-1017` 于 `2026-11-30T15:17:28Z` 将 `offpeak_*` 归 `0`（仅 `V4 Pro 0813` 与 `V4.1 Flash Eco` 保留 50% offpeak） | Pro 重新获得 **2× 并发优势**；DeepSeek 1017 谷时半价字段已撤 |
| **DeepAI / CodingPass / CommandCode** | `2026-12-01` 官网实时复核 | DeepAI `BLACKFRIDAY` `data-ends=2026-12-03T23:59:00Z` 仍在有效期内；CodingPass `Dec 25` 早鸟提示仍在；CommandCode 12.26 相关标识仍在 | 12 月在期活动确认有效 |
| **全量模型对照表** | `2026-12-01`（官方页实时提取） | 新增 [docs/models-matrix.md](./docs/models-matrix.md)：补齐 **OpenCode Go（31款）**、**CodingPass（27款）**、**Atlas Cloud（17款倍率表）**、**OpenDesign（13款 Coding + 18款旗舰）** 全量模型表，并附热门模型跨 5 家横向对照表 | 与 `openkodo-models.md`（68款）形成 5 大主流平台完整对照 |
| **专题建库** | `2026-12-01` | 从 [jundestiny-bit/ai_event](https://github.com/jundestiny-bit/ai_event) 提取订阅制专题：剔除大厂通用消费级订阅、纯按量 API 中转、GPU 算力云及语音/图像按量计费内容；重构为 `README.md` + `docs/coding-plans.md` + `docs/ide-and-domestic.md` + `docs/deals-and-risks.md` + `openkodo-models.md` | 聚焦高性价比订阅制与避坑 |

---

## 2026-11-30 复核（同步自 ai_event）

| 平台 | 本轮变化 | 影响 |
| :--- | :--- | :--- |
| **OpenKodo** | 快照 11-30、接口 `plans[].updated_at=2026-11-30T01:50:42Z`、模型最新 `2026-11-29T09:39:52Z`；目录 **71 → 68**（聊天 32 → **29**），下架 Fable 5.2 / Haiku 5.5 / Opus 5.5 / Sonnet 5.5，新增 `hy4-flash`（0.5/2、cache 0.02、Go 30/3,500）；`hy4` **0.834/2.501 → 6/18**、cache 读 0.042 → 0.3、Pro **$150/6,000（×2.5）**，其余 Pro ×2；DeepSeek 三款表内改 API 基准价 1.32/3.96、0.3/1.2、0.24/0.96（offpeak 为基准 50%） | 峰谷时段定义接口未返回，标历史参考/待核；计划金额未变 |
| **OpenDesign** | 官方 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00`，可见层仍未渲染；年付首年折扣矛盾仍在 | 12/05 由历史/第三方升为官方 HTML 证据，可见文案仍待核 |
| **OpenCode / CommandCode / DeepAI / Atlas / FreeBuff** | OpenCode Go Gemini 4 Argon 50% off 官方 pricing 页无促销/日期 → 待核；CommandCode GO `$1` 官方含 API access with credits，独立 Provider API `$15` 页消失、现行 MOAT `$10/月·$60/年` 待核；DeepAI `BLACKFRIDAY` 官方 `data-ends=2026-12-03T23:59:00Z`（北京 12/04 07:59）；FreeBuff 补「11/3 前创建账号保留其他模型至下线」 | 价格 / 额度 / 并发无实质变化；DeepAI「无截止」口径作废 |
| **智谱 / Z.ai & Continue.dev** | 智谱 Coding Plan 季付 8 折 / 年付 7 折官方确认（原待核 #4 解除），GLM-5.4 已向 Coding Plan 全量开放（1.5× GLM-5.3 额度）；Continue.dev 已被 Cursor 收购、开源 agent 仍免费 | 国内 Coding Plan 选型确定性提升 |

---

## 2026-11-29 复核（同步自 ai_event）

| 平台 | 本轮变化 | 影响 |
| :--- | :--- | :--- |
| **OpenKodo** | **Pro 月度池 $200 → $250**（接口 `updated_at` = 11-28 07:48Z）；**聊天模型 40 → 32**、目录 **79 → 71**（下架 Fable 5.1、Haiku 4.5、Opus 4.6/4.7/4.8、Opus 5、Sonnet 4.6、Sonnet 5） | 价格 / 单模型月上限 / 并发不变；**Pro 的杠杆从 10.05× 升到 12.6×** |
| **CommandCode** | 版本 v1.93.4 → **v1.93.5**（441 个版本） | 价格 / 额度不变 |
| **CodingPass** | Claude 线旗舰估算改为双档：Studio **51,300 Opus / 30,500 Fable**、Ultra **103,000 / 61,000** | 早鸟价与 12/26 涨价不变 |
| **DeepAI** | **新增黑五**：码 `BLACKFRIDAY` 30% off，首月 Pro $6.99 / Mega $20.99 / Giga $69.99 | — |
| **FreeBuff** | 「Unlimited」区确认为 **5 款**：Beam 1.0 / Nemotron 3.5 Lightning / Glyph Cluster / Solar Pro 4 / Solar Mini 4 | 「疑为轮换」待核解除 |
| **GitHub Copilot** | Fusion 模型费 30% off **延长至 12/31**（原记 11/30） | 决策窗口变宽 |
