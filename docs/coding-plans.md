<div align="center">

# 💎 海外第三方订阅制 Coding Plan 详表（主推 + 扩展 + 避坑归档）

[![Last Reviewed](https://img.shields.io/badge/数据复核-2026--12--25-2563eb?style=for-the-badge)](../changelog.md#2026-12-25-复核)
[![Scope](https://img.shields.io/badge/分类-高性价比主推%20vs%20避坑警示-ea580c?style=for-the-badge)](#三-避坑--缩水--低性价比警示专区)

[↩ 返回首页](../README.md) · [📊 6 家全量模型对照](./models-matrix.md) · [OpenDesign](#21-opendesignopen-designai设计-agent--编码混合-39) · [OpenCode Go](#22-opencode-console-goopencodeai最透明的额度矩阵-45) · [CodingPass](#24-codingpasscodingpassaiclaude-旗舰中心) · [🆕 扩展订阅总表](#overseas-extended) · [⚠️ 避坑专区](#三-避坑--缩水--低性价比警示专区)

</div>

> [!IMPORTANT]
> **单一真相源说明**：本页收录各海外方案的原始计费细则、窗口限制与避坑证据；实时 6 维总分排名与 SVG 看板统一由 [`data/scores.json`](../data/scores.json) 维护，最新变动见 [README 速报](../README.md) 与 [changelog.md](../changelog.md)。
> - **[ClinePass 已停售](#clinepass-archive)**：存量订阅与积分可用至 `2027-01-15`。

<details>
<summary><b>🔎 展开查看：计量口径、OpenKodo 03:05Z 差异与评分说明</b></summary>

- 本页「订阅制」指按月/年付费换取固定额度池（美元 / credits / 小时），区别于按 token 后付费。外部星级（\*）来自 [AIPlanHub](https://github.com/HsMirage/AIPlanHub)，综合得分按本库 [6 维度评分体系](../README.md#overseas-plans) 独立评定。
- **OpenKodo 03:05Z 口径差异**：`ai_event` 于 `12/03 02:44Z/03:05Z` 读取接口为 `32` 款（14 chat + 18 video），官网 `/models` 为 `36` 行（官网多出 `glm-5.2` 与 3 款 `MiniMax`），仅记录差异不推断下线；`Max $99` 仅官网列出。
- **OpenDesign Go 窗口**：站内与 API 共用额度，受 `5h` 与 `7d` 双窗口限制。`1214` 的[限时倍率与帮助页旧口径](#21-opendesignopen-designai设计-agent--编码混合-39)分开看。

</details>

![海外在售方案六维评分，ClinePass 仅展示历史分，Chutes.ai 已移出评分](../assets/coding-plan-scores.svg)

---

## 二、高性价比主推阵营（7 家）

<a id="21-opendesignopen-designai设计-agent--编码混合-39"></a>

### 2.1 OpenDesign（open-design.ai）—「设计 Agent + 编码混合」🥈 4.1★

**官网复核 2026-12-14（上线 `Year-End Sale up to 60% off`；`82 / 4.1★`）** ｜ 计量：每月模型用量额度池，Go 同时受 5 小时 / 7 天窗口限制，不结转；以工作空间订阅，**不限成员数、不收席位费**；仅支持升档 / 月转年，不可降档。官方页档位为 Go / **Go Plus** / **Go Pro** / **Go Max** / **Go Ultra**（含 `All 57` 款模型）。

- **Flash 1214 月等效**：[中文定价表](https://open-design.ai/zh/pricing/)列 Go / Plus / Pro / Max **`$140 / $190 / $425 / $710`**，按单用该模型计算。Go 首月 `$8`、原月付 `$10`；`$220` 对应 Eco，不能与标准版相加。
- **限时谷价**：同一张表另列活动周单用上限 **`$71.43 / $95.24 / $214.29 / $357.14`**。只是同一份额度能用得更多，不加赠、不改变重置时间，也不能用周额乘四估算月额。[倍率表](https://open-design.ai/model-credits/)谷价行列 `0.21×`，但提示仍写 10 月旧活动，不能据此确定本轮起止时间。
- **文档差异**：[帮助页](https://open-design.ai/help/billing/#when-do-credit-limits-reset)未标 `1214`，仍按标准 `0.5×` 列 Go `$10/5h`、`$30/7d`，Plus `$40/7d`；Eco 分别为 Go `$18/5h`、`$55/7d`，Plus `$74/7d`。Plus 无 5h 窗。新版 `1214` 的 5h 等效与具体账户实扣未核实。
- **重置与超额（12/23 复核）**：7 天从订阅激活时起算，站内与 API 共用。[官方计费规则](https://open-design.ai/help/billing/#when-do-credit-limits-reset)：适用的 Coding Plan 额度（含 5h / 7d 窗口）→剩余会员赠金 / 旗舰额度→已有 API Wallet 余额依次扣减。Plus / Pro / Max 的 Coding 模型可自动转用剩余会员额度（无 5h / 7d 窗口）；对当前档位与调用入口允许的模型，适用额度耗尽后即使关闭 Auto top-up 也会自动扣已有 API Wallet。自动充值仅负责补充钱包，关闭不等于禁止消费余额；钱包也耗尽或模型不适用时才暂停。实际账户扣费未测。

- **12/16 版本核对**：[标准版 `1214`](https://x.com/OpenDesignHQ/status/2132536131841671541) 直连原厂、未量化，按 [Coding Plan 规则](https://open-design.ai/model-credits/)所列限时倍率 `0.42×` 扣除；[Eco](https://go.open-design.ai/models/deepseek-v4-1-flash-eco/) 按 `0.27×`，模型页列多路由故障切换，不能据此确认固定直连或已升 `1214`。[API 模型页](https://go.open-design.ai/models/deepseek-v4-1-flash-1214/)展示的折扣单价不是套餐倍率，生效时间与实扣未核实。
- **12/23 Router 独立 API 版本核对**：新公开 ID [`deepseek-v4.1-flash-eco-1214`](https://router.open-design.ai/models/deepseek-v4-1-flash-eco-1214/) 报每百万未缓存输入 / 缓存读取 / 输出 `$0.30 / $0.006 / $1.20`，与[标准 `1214`](https://router.open-design.ai/models/deepseek-v4-1-flash-1214/) 当前 `$0.06 / $0.0012 / $0.24` 相比为 `5×`；[未标版本 Eco](https://router.open-design.ai/models/deepseek-v4-1-flash-eco/) 另报 `$0.105 / $0.0021 / $0.42`。三张公开 API 模型卡不可混用，不能推断订阅 Eco 已迁移、额度倍率改变或实际扣费。
- **12/24 午间巡检补充（[OpenDesign 定价页](https://open-design.ai/pricing/) `12/23 PST`）**：Go 池上线 **`Kimi K3.2 Flash`**（Go `$80/月` / Plus `$105/月`）、**`Claude Sonnet 5.6`**（Go Plus 起）与 **`Claude Opus 5.6`**（Go Pro 起）。

| 档位 | 原月付 | 年终首月 | 首年预付（折合/月） | 月额度上限 | 构成 | 并发 |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| **Go** | $10 | $8 | $84（$7/月） | **$220** | 仅 Coding Plan（无旗舰） | 10 |
| **Plus** | $20 | $16 | $168（$14/月） | $310 | Coding $290 + 旗舰 $20 | 20 |
| **Pro（最受欢迎）** | $100 | $80 | $720（$60/月） | $780 | Coding $660 + 旗舰 $120 | 30 |
| **Max** | $200 | $160 | $1,200（$100/月） | $1,410 | Coding $1,110 + 旗舰 $300 | 50 |
| **Ultra** | $500 | $300 | $2,400（$200/月） | $3,200 | Coding $2,500（$625/7d）+ 旗舰 $700 | — |
| **Ultra** | $750 | $450 | $3,600（$300/月） | $5,400 | Coding $4,200（$1,050/7d）+ 旗舰 $1,200 | — |
| **Ultra** | $1,000 | $600 | $4,800（$400/月） | $8,000 | Coding $6,000（$1,500/7d）+ 旗舰 $2,000 | 100（500 RPM） |

- **[年终活动](https://open-design.ai/model-credits/)**：活动期内符合条件的新购、升级或续订；升级或月转年替换旧窗口，不叠加。Go / Plus 不享不限量。指定 10 款（含 GLM-5.4、MiniMax M4、Muse Ember 1.1、DeepSeek V4.1 Flash 1214 / Eco）月付 / 年付不限量天数：Pro **7 / 14**，Max **7 / 30**，Ultra 按上表从低到高为 **14 / 90、30 / 180、30 / 365**。Claude / GPT 不在内，Pro / Max 优惠 `10% / 20%`，Ultra 分别优惠 `25% / 30% / 35%`。
- **[额度规则](https://go.open-design.ai/)**：Ultra 的 Coding 池有 7 天上限、无 5 小时窗口；旗舰池不受这两个窗口限制。两池均为共享用量，不是现金。活动仍受公平使用、并发和规格限制，超规格扣额度；站内优惠不自动延伸至 API、MCP 或 CLI。

**Coding Plan（15 款；另列限时谷价与历史活动，Go / Plus / Pro / Max）**：

| 档级 | 代表模型 | 额度（四档） |
| :--- | :--- | :--- |
| 主力 | DeepSeek V4.1 Flash 1214 | $140 / $190 / $425 / $710（月等效；Go 预估 173,333 次 / 7 天，非保底） |
| 限时谷价 | 同一款 1214，活动周 | $71.43 / $95.24 / $214.29 / $357.14 每周等效（不叠加） |
| 次档 | V4 Pro、Kimi K2.7 Code、GLM-5.3 Flash、MiniMax M3.1 Flash、Hunyuan 4 Flash、Hy4 Preview、DS V4 Flash、V4 Flash Vision Exp | $60 / $80 / $180 / $300 |
| 小档 | MiMo V2.6 Pro / Flash、新增 Claude Haiku 5.5、新增 GPT-6 Luna | $15 / $20 / $45 / $75 |
| 新增 | **MiniMax M4**（12/05 新增） | $60 / $80 / $180 / $300 |
| Eco | DeepSeek V4.1 Flash Eco | $220 / $290 / **$660** / **$1,110** |
| 历史活动 | DS V4.1 Flash Off-peak promo（Motion Week，10/20 官宣当周全日谷价，非现行费率；不叠共享额度） | $60 / $80 / $180 / $300 每周等效 |

<details>
<summary><b>🕒 展开查看：OpenDesign 12/05–12/08 历史旗舰列表、黑五结束记录与口径矛盾留档</b></summary>

**旗舰 22 款（历史）**（「View all 22」口径，12/05 实采）：GPT-6 Astra、Claude Fable 5.2/5.1、Opus 5.5、GPT-6 Sol、GPT-6.1 Terra、**GPT-6.2 Astra / GPT-6.2 Sol**（12/05 新增）、Kimi K3.1 Pro、Muse Ember、Muse Spark 1.3、Gemini 4 Neon/Hydrogen/Argon/Carbon、Kimi K3、Grok 4.7、Gemini 3.8 Flash、Claude Sonnet 5.5、Muse Wonder、GLM-5.3 Flash-X、**Hunyuan 4 Flash**（12/05 新增）。`12/16` [Coding 表](https://go.open-design.ai/)已列 Hunyuan 4 Flash，不重复计入现行旗舰数。

> - 旗舰款数在 **18 / 20 / 24** 之间反复（11.25 标准页 20 款、黑五模板 24 条；11.28 回 18 款），但**价格 / 额度 / 并发三轮完全一致**，按款数做决策不可靠。
> - **[续费价格](https://go.open-design.ai/#faq)**：月付优惠后按原月价续；年付一次收全年，表中月均价不是月扣款。Go / Plus / Pro / Max 次年卡面价分别为 `$120 / $240 / $1,200 / $2,400`；Ultra 次年金额、个别账户资格和实扣待核。`12/06` 旧卡面 `$84/$168/$840/$1,680` 仅作历史记录。
> - **黑五窗口正式结束（12/05 实采）**：官方 HTML 常量已清空为 `blackFridayEnd=""`（`start=2026-11-21T18:00+08:00` 保留），黑五倒计时已下线；12/06 卡面仍显示 30% 年付折扣及新月订首月 20% off，不能视为黑五延续。
> - **Go 窗口与计费口径矛盾（`12/08` 实查核实）**：
>   1. **“闲时半价”与“全天固定费率”直接矛盾**：`corouter` 模型目录页（`deepseek-v4-1-flash`）写明 *“闲时美元单价再降 50%（折后 `$0.033/$0.132`）”*，但官方 [帮助中心 FAQ](https://open-design.ai/zh/help/faq/) 明文规定 *“日常情况下，DeepSeek V4.1 Flash 采用**全天统一固定费率**，不区分高峰与闲时”*，仅「限时谷价」活动周才下调倍率；此外子域还残留黑五 `0天23:59:59` 假倒计时条幅。
>   2. **`12/08` 历史口径**：`$220` 为 Eco 月等效；当时标准 Flash 为 `$10/5h`、`$30/7d`、`$120/月`，不作 `12/16` 标准 `1214` 活动额度。
>   3. **结算进位粒度未披露（待核）**：模型页费用计算器展示 6 位小数（`$0.001188`），官网与 FAQ 均未说明真实结算精度，社区用户实测反馈后台仅保留 4 位小数且逢零头向上进一（如 `$0.00015 → $0.0002`）。

</details>

- **HappyWan**（[官网套餐表](https://open-design.ai/pricing/) · [官方发布](https://x.com/OpenDesignHQ/status/2130007234541445196)）：API-only，Plus / Pro / Max / Ultra 可用，Go 不含；公布起价 **$0.05/秒**，未实测账单。
- **Nano Banana 3 首年活动，另于标准价表**（[活动页](https://banana3.live/)）：新注册 100 张 Lite；年付 Plus `$168` 列模型访问，Pro `$720` 列 7 天 1K 不限量，Max `$1,200` 列 30 天 2K 不限量。普通 Go 资格、截止、续费与实际结账金额未核实。

---

### 2.2 OpenCode Console Go（opencode.ai）—「最透明的额度矩阵」⭐ 4.5★

> **OpenCode Go Fast**：[Go 模型目录](https://opencode.ai/inference/go/v1/models)中 `Kimi K3.1 Pro Fast` 和 `GLM-5.3 Fast` 单用月等效上限均为 Go `$20`、Go Plus `$80`、Go Teams `$25/人`。各路共用套餐额度，不叠加；可能回退普通路线，不能保证固定速度。
**客户端不是订阅额度**：[OpenCode v2.6.6](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)（12/20）更新桌面会话侧栏、模型目录与终端/SDK；发布说明没有宣布 Go 扩容或重置。核对预算请用 [Go 套餐表](https://opencode.ai/console/go)：基本档 `$10/月`（税前），所列模型共享限制。

**官网复核 2026-12-23** ｜ [Go 套餐表](https://opencode.ai/console/go)（当日列 **`33 models`**，现行表见下）：**新增 `Kimi K3.2 Flash` (`New`)**——`Go` **`2,650 次/5h · $15/月`** / `Go Plus` **`10,600 次/5h · $60/月`**（`SubQ Savant 1.4 Free` 当日限区限时，现已转付费）；**`Step 5` 限时提额已回调**——`Go` 由 `$60 → $15/月`（`1,700 → 426 次/5h`）、`Go Plus` 由 `$180 → $60/月`（`5,110 → 1,700 次/5h`）；`Kimi K3.1 Pro`（`$60/$120`）与 `GLM-5.3`（`$200/$400`）维持不变。同档模型扣同一个共享用量；美元数是仅使用对应模型的等效上限，5h 请求数为估算。[5h 窗口](https://opencode.ai/docs/console/go/#usage-limits)从首次使用额度起算，限月额度 20%；周上限为月额度 50%，每周一 08:00（北京）重置；触限可开启 Extra Usage 从余额继续使用（[Teams 默认开启](https://opencode.ai/console/go)）。付费 Go 客户端支持 OpenCode / Claude Code / Codex / Pi / Hermes。

**12/24 套餐表**：[现行 34 款矩阵](./models-matrix.md#opencode-go-current)中 Savant 1.4 已不是限时免费，1.5 亦为付费限区路线。单用任一款的月 / 5h / 周等效分别为 Go `$30 / $6 / $15`、Plus `$120 / $24 / $60`；混用按比例共扣，不是两份额度。[隐私条款](https://opencode.ai/docs/console/go/#privacy)：两款均不训练，内容通常保留 30 天，安全审查可更久，不能用于要求零留存的代码。

**API 复核 2026-12-24** ｜ [Go 模型接口](https://opencode.ai/inference/go/v1/models)共返回 **`42` 条**：
- **`step-5`**（`featured: true`、`zdr: true`、`training: false`）：确认为 **`Go $15 / Go Plus $60 / Go Teams $20`**（若部分中文页/缓存截图仍显示 `$60 / 1,700 次`，以实时 API 与现行套餐为准）。
- **`kimi-k3.2-flash`**（`featured: true`、`zdr: true`、`training: false`）：`Go $15 / Go Plus $60 / Go Teams $20`。
- **`subq-savant-1.5`（新 `featured: true`）** 与 **`subq-savant-1.4`（降为 `featured: false`）**：两者在接口均标 **`Go $30 / Go Plus $120 / Go Teams $35`**（`limited_regions: true`、`training: false`、`zdr: false`）。
- **Fast 扩展（`featured: false`）**：`glm-5.3-fast` 与 `kimi-k3.1-pro-fast` 均为 **`Go $20 / Go Plus $80 / Go Teams $25`**（`zdr: true`、`training: false`）。
- **决策模型（`12/25` API 核实，`featured: false`）**：**`jev-1.14`** 与 **`jev-1.16`** 同为 **`Go $10 / Go Plus $40 / Go Teams $15`**（`zdr: true`、`training: false`、`limited_regions: true`）。

| 档位 | 月价 | 说明 |
| :--- | ---: | :--- |
| **Go** | $10 | 不设适用于所有模型的统一美元月上限；某模型若为 `$60/月` 等效，则为 `$12/5h`、`$30/周` |
| **Go Plus** | $40 | 不同模型额度倍率不同，见官网套餐表；旧快照不能代替现行目录 |
| **Go Teams** | $20/人·月（[1 席起](https://opencode.ai/docs/console/go/#how-it-works)） | 每人独立额度，各模型月上限比 Go 高 $5；中途加入按剩余天数折算收费（最低 $1）并获同比例月额度，下个整周期恢复 $20/人；不含服务账号 |

- **关键额度（Go / Plus / Teams 每人）**：[公开接口](https://opencode.ai/inference/go/v1/models)的 `go.monthly_usage` 显示，[标准 Flash 1214](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash.toml) 月等效 `$100 / $200 / $105`，[Fast 1214](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash-fast.toml) 为 `$20 / $80 / $25`。基础 Go 的 5h / 周上限分别为标准 `$20 / $50`、Fast `$4 / $10`，按比例共用，不叠加。Fast 输入、缓存、输出同一时段标价均为标准的 `2×`；相同 token 构成下，按月上限折算，基础 Go 预计消耗比例为标准的 `10×`，非账单实测。
- **其他模型（Go / Plus）**：GLM-5.4 $15/$60；MiniMax M4 $15/$60；Kimi K3 $15/$60；Kimi K3.1 Pro **$60/$120**（5h 588/1,180）；Qwen4 Max $15/$60；GLM-5.3 **$200/$400**；MiMo-V2.6-Flash 30,100 次 / 5h；LongCat 2.5（已转付费）5h 11,400/45,700、月 $60/$240。
<details>
<summary><b>🕒 展开查看：OpenCode Go 12/09–12/16 历史目录快照（30→31 款演进）</b></summary>

- **目录（12/09 官网套餐表 30 款）**：此前 `12/05` 快照为 31 款；现不列 `Hy4 preview` 与 `Hy3`，新增 `SubQ Savant 1.4 Free`（限时、独立每日上限）。`GLM-5.4` 与 `MiniMax M4` 仍标 `New`；Console 免费模型不是通用 API 中转。
- **目录（12/12 官网套餐表 31 款）**：新增限时 `DeepSeek V4.1 Flash Fast`，Go / Plus 的 5h 估算为 `4,330 / 17,300` 次，单独使用时月等效 `$20 / $80`。与标准版共用套餐额度，未公布截止日。
- **目录（12/13 英文套餐表 30 款）**：[官网](https://opencode.ai/console/go)不再列 Flash Fast，不据此推断端点停服。Beam、Iceman、SubQ 仍标限时；`∞` 指不占共享用量，另有每日上限。
- **Step 5 限时加量（已于 12/22 结束）**：[Go 套餐表](https://opencode.ai/console/go)当时显示 Go / Plus 月等效 `$60/$180`，5h 估算 `1,700/5,110` 次；[活动公告](https://x.com/StepFun_ai/status/2129999710362718286)期限至 `12/22 00:00`（北京），现已回调 `$15/$60`。
- **目录与免费预览（12/14）**：早间快照 `31` 款，本轮[英文套餐表](https://opencode.ai/console/go)计 `30` 行，差异不作为停服证据。[Console](https://opencode.ai/docs/console/models/#free-models)另列限时 `hy4-flash-free`（供应商零留存、不训练）和 `muse-ember-1.1-free`（限区、有日限、不训练、留存 30 天）。[免费聊天仅限 OpenCode](https://opencode.ai/docs/console/api/inference/#authentication)，其他客户端即使带 Key 也返回 `403`；付费 Go 的客户端范围不同。
- **目录（12/16）**：[英文套餐表](https://opencode.ai/console/go)共 `31` 行，标准版标 `1214`，5h 估算 `43,300 / 86,700` 次；新增 Muse Ember 1.1 Free，与 SubQ 均限区、限时。Fast 在[接口](https://opencode.ai/inference/go/v1/models)标 `featured: false`，不计入这 31 行。两条付费 Flash 路由均标 `go.zdr: true`、`go.training: false`，仅为接口声明，不外推至其他路由或视作独立审计。

</details>

- **[个人订阅周期](https://opencode.ai/docs/console/go/#billing-cycles)**：`3 / 6 / 12` 个月总价分别为 Go `$28.50 / $55.50 / $108`、Plus `$114 / $222 / $432`，用量仍按月重置。Teams 仅月付。
- **基础 Go 赠送（12/12 复核）**：[Gift Go](https://opencode.ai/docs/console/go/#gift-go)仅供送给他人，`1 / 3 / 6 / 12` 个月分别 `$10 / $28.50 / $55.50 / $108`（税前），Checkout 一次性预付，不扣工作区余额，赠送方不自动续费；逐步开放，档期依账号与付款记录。接收方不能用 Go Plus、Teams 或发票结算工作区；符合资格的现有 Go 账号排在当前付费周期之后。未领取可全退，30 天未领取自动退；已领取通常不退，以当地规则为准。
- **查看 Go 用量**：[OpenCode v2.4.6](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)起，TUI / Desktop 可用 `/usage` 查看已连接 Go 的 5h、周、月窗口；Desktop 的 Providers 设置也显示用量。不用发推理请求来查看。
- ⚠️ 维护者实测：**有人发现缓存命中被人为干预**，重度依赖 Prompt Caching 的实际成本高于宣传价。
- ⚠️ Gemini 4 Argon 50% off（11/30 口径）在官方 pricing 页未见促销或日期，标**待核**；不要按已确认折扣预算。
- ⚠️ **`12/08` 黑历史与条款隐患实查（`88 → 85 / 4.3★ · A 级`）**：
  1. **Console 托管 Key 重大泄露事件（`2026-10-16~17`）**：旧系统遭未授权访问（官方关联大规模模型蒸馏攻击），波及约 **`1.4%` Console 用户**并导致 OpenAI/Anthropic/Google API Key 遭盗刷数百至数千美元（纯本地不接托管 Console 的 CLI 不受影响）。
  2. **Anthropic OAuth 封号风波（`2026-01`）**：早期支持用户挂 Claude Pro/Max OAuth 调用，因 harness 未对齐 Anthropic 缓存断点引发高额消耗与大面积封号，最终被迫下线内置 OAuth 支持。
  3. **Go 订阅边界与社区异常**：[官方文档](https://opencode.ai/docs/console/go/)要求聊天客户端持续传递同一会话标识以优化路由和缓存；可识别部分原生标头，`DeepSeek Harness` 部分路径仍缺失，不等于必然缓存失效（GitHub `#44592` 等另有暴扣反馈）；模型池内 `Muse Spark 1.2/1.3 Contributor` / `Iceman Free` 为非 ZDR 训练通道，`Beam` / `Grok` / `GPT 6` / `Haiku` 留存 `30` 天、`Gemini 4 Argon` 留存 `55` 天，且 DeepSeek 零留存协议**逐月续签**（当前仅签至 `2026-12-31`）；社区偶发 Go 被风控误封（*"fraud or breach of terms"*）但自动续费仍在扣款、以及免费层高峰首条即 `HTTP 429`（冷却 `14–21h`）与 `HTTP 403` 误杀。

---

### 2.4 CodingPass（codingpass.ai）—「Claude 旗舰中心」

**官网复核 2026-12-23（`72 → 75 / 3.8★` · B 级）** ｜ [定价页](https://codingpass.ai/pricing)主价卡按**「首月优惠 → 次月常规价」**展示：Go 首月 `$10`、次月 **`$15`**（年 `$150`，`4×`）；Plus 首月 `$30`、次月 **`$40`**（年 `$400`，`5×`）；Pro 首月 `$100`、次月 **`$110`**（年 `$1,100`，`4.55×`），较 `12/18` 一度挂出的 `$20/$50/$130` 明显回落。Go 次月价在 FAQ 也为 `$15`；但 FAQ 对 Plus/Pro 仍称连续同档会保留促销价，不能据价卡确认这两档的实扣续费价。严评回调：**`杠杆 25→27`、`透明 12→13`**（`稳定 9 / 覆盖 12 / 生态 11 / 合规 3` 不变），总分 **`75 / 3.8★`**。 [官方日志](https://codingpass.ai/changelog)已公告支持支付宝；付款方式不改变额度或开票主体。
<details>
<summary><b>🕒 展开查看：CodingPass 12/07–12/12 历史扩容与对比记录</b></summary>

> **12/09 扩容复核（Go/Plus/Pro 扩至 `15 / 22 / 27` 款）**：[12/08 官方日志](https://codingpass.ai/changelog)新增 **`GLM-5.4` · `MiniMax-M4` · `Qwen4 Max`**；既有 `Qwen3.8 Flash` [改列较低单模型子上限](https://codingpass.ai/zh/usage-limits)。四款按月 / 周 / 5h 分别为 Go **`$24/$24/$4`**、Plus `$75/$75/$12.50`、Pro `$180/$180/$30`；仍扣共享池。`DeepSeek V4.1 Flash 1017` 等七款仍属 Go `$40/月 · $30/周 · $6.66/5h` 组。
>
> **12/12 复核（Go / Plus / Pro `15 / 22 / 28` 款）**：[官方日志](https://codingpass.ai/changelog)确认 `gpt-6.3-astra` 开放给 Pro 和团队套餐。个人 Go / Plus 不含；[Pro 月 / 周 / 5h 上限](https://codingpass.ai/usage-limits)为 `$500 / $250 / $83.33`，与其他模型共享，并非额外赠额。
>
> **12/07 对比结论（OpenKodo 已因硬限额回滚而不推荐）**：Plus `$30`（`12/26` 后 `$40`）给 `$200` Claude 池，实用量远超被砍至 `$25` 的 OpenKodo Pro；主要短板在并发仅 `2–4` 路（含 Subagent）、`5h 16.7%` 触顶断流（仅能买 Reset Card）及开源按 `1:1` 官价扣费偏贵，主要适合刚需 Gemini 4 / Grok 4.7 / Kimi K3 补全者。

</details>

| 档位 | 活动月付 | 常规月付 | 旗舰主打 | 月 / 周 / 5h 共享额度 | 范围 | 并发 |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| **Go** | $10 首月 | $15 | Claude Sonnet 5.6（价卡口径，见下方差异） | $60 / $30 / $10 | 个人 | 2 |
| **Plus（推荐）** | $30 | $40 | Claude Opus 5.6 | $200 / $100 / $33.33 | 个人 | 4 |
| **Pro** | $100 | $110 | Claude Fable 5.2、Opus 5.6 | $500 / $250 / $83.33 | 个人 | 10 |
| **Team** | $200 | — | 5 席共享 $800，**无 5 小时上限** | — | — | — |
| **Business** | $500 | — | 10 席共享 $2,000 | — | — | — |

**Claude plans（纯 Claude 线）**：

| 档位 | 月价（早鸟） | 月额度 | 旗舰估算 | 并发 | 5h 上限 |
| :--- | ---: | ---: | :--- | ---: | ---: |
| **Starter** | $25 | $100 | Opus ≈1,710 次 | 3 | $16.66 |
| **Builder** | $60 | $500 | Opus ≈8,550 次 | 5 | $83.33 |
| **Studio** | $249（12.26 起 $299） | $3,000 | Opus ≈51,300 / Fable ≈30,500 次 | 10 | $500 |
| **Ultra** | $499 | $6,000 | Opus ≈103,000 / Fable ≈61,000 次 | 20 | $1,000 |

可与 Go/Plus/Pro 互转；另设 Enterprise（Custom/Invoiced，未标价）。

> [!WARNING]
> [模型目录](https://codingpass.ai/models) · [额度表](https://codingpass.ai/usage-limits)：当前目录共 `33` 款，不代表 Go 全收录；`deepseek-v4.1-flash` 的目录与限额表均已标 `1214`。[定价页](https://codingpass.ai/zh/pricing)列 Sonnet 5.6 为 Go 旗舰，但 [12/22 发布日志](https://codingpass.ai/changelog)对 Sonnet 与 Opus 5.6 均仅列 Plus、Pro 和团队。Go 的 Sonnet 按公开价卡列示，未实测账号授权；Opus 从 Plus 起无此冲突。团队不套用个人窗口。个人超限返回 `429`，不自动转 PAYG。
>
> **[全额退款](https://codingpass.ai/refund-policy)**：每笔付款后 `14 天内` 用账户邮箱申请，且后台用量不超过该笔款覆盖的**首个月共享额度的 `5%`**。年付也只按一个月算；[Go / Plus / Pro](https://codingpass.ai/pricing) 对应 `$3 / $10 / $25` 用量，不是退款金额。续费、促销和试用付款同样适用；重置卡、团队额外用量除外，错扣另处理。仅取消不退款；退款后订阅及剩余赠期终止，已退优惠不能重领或保留锁价。

> [!CAUTION]
> **隐私/实体/额度隐藏规则（`12/08` 官方条款实查，历史 `75 → 73` · `12/18` 重审 `80 → 78 / 3.9★`）**：
> - **主体与审计**：[主体](https://codingpass.ai/about)为美国怀俄明州 `NewRate LLC`；[安全页](https://codingpass.ai/security)未提供 SOC 2 报告。提供美元账单，不等于中国大陆增值税发票。
> - **默认开启 OpenAI 广告像素回传购买行为**：源码实测嵌入 **`bzrcdn.openai.com/sdk/oaiq.min.js`**，在 EU/EEA/UK/瑞士以外地区**默认开启**；用户购买订阅或充值时，服务端主动向 OpenAI 发送 **套餐类型、消费金额以及邮箱/账户 ID 的 SHA-256 哈希**。
> - **Go 子上限与并发算 Subagent**：名义 `$60/月` 共享池之内仍受上述单模型上限约束；`2/4/10` 并发配额 **把 Claude Code subagent 与后台调用全部算在内**，撞线直接 `429`。

---

### 2.5 CommandCode（commandcode.ai）—「激进低价 + 充值结转」🥉 3.6★（`71 / 3.6★ · B- 级`）

**复核 2026-12-16（[套餐与用量](https://commandcode.ai/docs/resources/pricing-limits)；Terms 沿用 `12/11` 核对的 `2026-10-29` 版本）** ｜ 计量：官网宣传月度美元额度 + 超额充值，实查官网 Terms 后发现多项条款与宣传页存在实质落差；全档均加 **`+ processing fee`**、GO `$1` 仅 **`Limited usage analytics`**（`24h` 滚动窗）。

| 档位 | 月价（均另加 `+ processing fee`） | 额度 | 请求估算 | 模型范围 |
| :--- | ---: | :--- | ---: | :--- |
| **GO** | $1 | 最高 $10 | ≈9K | 仅 Command Code 内用；[Provider API](https://commandcode.ai/docs/provider) 即使另有 Credits 也返回 `403 upgrade_required` |
| **GOAT** | $10 | 最高 $100 | ≈75K | + Ling 3.1 Flash / DS-V4.1-Flash / GLM-5.3 Flash 各 $100；**Provider API 按本档 Credits 及模型权限计量** |
| **Pro** | $20 | 最高 $110 | ≈100K | 按模型设限，**不含 [GPT-6.3 Astra](https://commandcode.ai/models/gpt-6-3-astra)** |
| **Max 10×** | $100 | 标准 $150 / 高级 $100 | ≈230K | [GPT-6.3 Astra](https://commandcode.ai/docs/plans/max) 月上限 $100；套餐 5h / 周窗 $45 / $90 |
| **Max 20×** | $200 | 标准 $300 / 高级 $200 | ≈370K | GPT-6.3 Astra 月上限 $200；套餐 5h / 周窗 $90 / $180 |
| **MOAT** | $10/月 或 $60/年 | PAYG 折扣会员 | — | `GLM-5.3 Flash` 70% off、`GLM-5.3` 65% off、`DS V4.1 Flash` 60% off（`12/11` 核实，原 `Provider API $15` 已下线） |
| **Team Pro** | $40 | $40 | ≈35K/月 | 团队协作 + API；5h / 周窗 `$12 / $24` |

- **额度口径**：GO / GOAT / Pro 的 5h 滚动上限依次为 `$3 / $20 / $22`，滚动周上限 `$6 / $50 / $55`。请求数是混合用量估算，Max 高级上限不加标准额度。GOAT、Pro、Max、Team 的 [Provider API](https://commandcode.ai/docs/provider) 按本档 Credits 和模型权限计量；无订阅可另走按量。**`12/23 08:00`（北京 / `00:00 UTC`）起强制 Session ID**：`GOAT / Pro / Max` 调用 `/v1/chat/completions`、`/v1/responses`、`/v1/messages` 须带 `CommandCode-Session-Id`（或回退头 `X-Claude-Code-Session-Id`、`session-id`、`x-session-id` 等），缺失返 **`HTTP 400 session_id_required`**（不扣费；Decision/图像豁免）。**`12/24` 上新**：[**`Tencent Hy4.1 Flash`**](https://commandcode.ai/models/hy4-1-flash)（`tencent/hy4.1-flash`，`$0.07` 入 / **`$0.003` 缓存读** / `$0.28` 出，`1.02M` ctx）。
- **[限免与日限](https://commandcode.ai/docs/resources/pricing-limits)**（北京）：SubQ Savant 1.4（`1,000 次/日`）已于 `12/17 16:00` 移除；**`Crux Alpha`（`crux-alpha:free`）`12/23` 复活并翻倍至 `1,000 次/日`，延期至 `2027-01-05 08:00`（北京 / `00:00 UTC`）**；另余 Glyph Cluster、Flint 1.1、Beam 1.0 Contributor 各 `1,000 次/日`（均可能留存并用于训练，不支持 ZDR）及 `MiniMax-M3 2×`。`CommandCode-Session-Id` 强制要求已于 `12/23 08:00` 生效。
- **模型版本与历史活动**：[标准 Flash 1214](https://commandcode.ai/models/deepseek-v4-1-flash-1214) 沿用 `deepseek/deepseek-v4.1-flash`；[Ultrafast](https://commandcode.ai/models/deepseek-v4-1-flash-ultrafast) 未确认升级。**`12/23` 实查上线 [`Claude Opus 5.6`](https://commandcode.ai/models/claude-opus-5-6)（`$4/$0.20/$20`，限 `Max $100/月` 起）与 `Claude Sonnet 5.6`（`$2/$10`）**，目录扩至 `122 models`。Muse Ember 1.1 的上期限免标至 `12/15`（时区未注明），不再按免费预算。
- ⚠️ **实测提醒与 `12/08` Terms 法律条款核实（`72 → 63 / C 级`）**：
  1. **Terms 推翻高倍杠杆宣传**：`commandcode.ai/terms` 明文写明 **订阅最多只保证 `1:1` API 额度**（*"do not guarantee any ratio greater than 1:1"*），所有额外/促销/赠额（Additional Credits）**按“售完即止”提供，公司可随时不经通知削减、撤销或使其过期**。
  2. **“不退款、不结转” vs “永不过期”口径打架**：Terms 明确 `All fees are final, non-refundable` 且 **`unused credits and capacity do not roll over to any subsequent period`**（未用订阅月额度随账单周期清零，仅部分额外 Top-Up 说明称不随周期过期）。
  3. **多号封号与仲裁/上报条款**：严禁同一人多账号（含 `$1` GO 档），违者可 **永久不可撤销封号且不退款**；强制特拉华州 JAMS 仲裁；合规条款允许**自行决定向执法机构报告 Inputs / Outputs**。
  4. **工程与售后异常**：多人反馈下午延迟 10–40 秒；`/internal/usage` 控制台统计存在不同步；Agent 长循环与恢复会话易因前缀/TTL（10–60 分钟）触发 **Prompt Cache 失效并暴扣输入 token（GitHub `#392` 等）**；社区反馈账单/退款工单处理耗时数周。

---

### 2.6 Atlas Cloud Coding Plan（atlascloud.ai）—「机制最像主打四家的竞品」

**官网复核 2026-12-06** ｜ 计量：points（输入 token × 输入倍率 + 输出 × 输出倍率），双轨「周额度（周一 00:00 UTC 重置）+ 月总额」，任一达到即暂停；比按量付费省 35–50%。

| 套餐 | 月价 | 每周点数 |
| :--- | ---: | ---: |
| **Starter** | $10 | 16.5M |
| **Lite** | $20 | 33M |
| **Plus** | $50 | 82.5M |
| **Max** | $100 | 165M |
| **Ultra** | $200 | 330M |
| **Enterprise** | $500 | 825M |

- 按量包（90 天有效）：$99→280M / $299→850M / $599→1,700M points。
- **17 个纯开源模型**：DeepSeek 6 / GLM 4 / Kimi 3 / 豆包 2 / Qwen 2。**无 MiniMax 行**（页面文案仍提），**无任何 Claude/GPT/Gemini**。
- 倍率示例：`deepseek-v4.1-flash` 0.5/1.98（省 50%）、`glm-5.3-flash` 0.4/3.96、`kimi-k2.7-code` 1.72/7.26、`Doubao Seed 2.1 Turbo` 1.19/5.94；**`12/05` 调价**：`qwen/qwen3.8-max` 由 `1.19/5.94` 上调至 **`3.96/11.88`**（cache 写 `4.95`/读 `0.5`，省 40% 不变）。
- **黑五文案**：「Get up to 20% extra credits when you top up」充值加赠文案已于 `12/07 21:15` 实采确认从官网下线（已结束）。
- **计费与重置补正（12/13 复核）**：周额度与月额度双帽于 **每周一 `00:00 UTC` 重置**（不结转）；官网 `Supported Models and Multipliers` 表已逐模型列明 **`Cache Write Multiplier` 与 `Cache Read Multiplier`**；文档声称覆盖 MiniMax 但目录实无该系列。
- 客户端覆盖最广：Claude Code、Cursor、Cline、Codex CLI、Roo Code、Kilo Code、OpenCode、OpenClaw 等 20+。
- 全站唯一公开全部 token 倍率表。

---

<a id="三-避坑--缩水--低性价比警示专区"></a>

## 三、⚠️ 避坑 / 缩水 / 低性价比警示专区

> [!CAUTION]
> 以下平台存在**隐私与数据可售卖/训练授权风险、同价严重缩水、存续性存疑、暗倍率反弹或黑箱路由**问题，已从主推阵营移入本专区，供订阅前排雷参考。

<a id="31-charm-hyperhypercharmland--1改版同价缩水-7-倍"></a>

### 3.1 Charm Hyper（hyper.charm.land）— ⚠️ 1★（改版同价缩水 7 倍）

**复核 2026-12-13（官方 Docs/FAQ + `/v1/models`）** ｜ 计量：Hypercredits（1 credit ≈ 5¢）；Shred 档**周刷新**（周日 00:00 UTC）+ 5h 滚动窗限流 + 2–12 路并发限制；Bundle 永不过期；只卖开源模型，含自研路由模型 Prism。目录 **19 款**。**`Free` 档已正式下线（`retired`）**；**Shred 档非 ZDR 且自 `2026-10-14` 起用于模型训练**（仅 Prepaid 与 Business `$30/人·月` 享 ZDR）。

| 档位 | 月价 | 额度 | 5h 上限 |
| :--- | ---: | :--- | ---: |
| ~~Free~~ | ~~$0~~ | **已下线（`retired`）** | — |
| **Shred Diet** | $10 | 180 credits/**周**（≈$54/月） | 100 |
| **Shred Classic** | $20 | 250 credits/**周** | 150 |
| **Shred Energy** | $50 | 400/周 | 250 |
| **Shred Nitro** | $100 | 690/周 | 400 |
| **Shred Animal** | $200 | 1,200/周 | 700 |
| **Bundle $5/$10/$20** | — | 100/200/400 credits 永不过期 | — |
| **Business 系** | $30–$220/席 | 同额度 + ZDR 零数据留存 | — |

- **模型目录 19 款**：Prism 三款（prism / prism-core / prism-flash）+ DeepSeek 3（v4.1-flash-1017 / -economy、v4-pro-0813）+ Kimi 2 + GLM 2 + MiniMax 1 + Qwen 5 + gpt-oss-120b + gemma-4-26b + muse-spark-open。价格：Prism in $2.2 / out $11、Prism-Flash $0.33/$1.31（沿用 11.21）。
- **避坑原因**：
  1. **10.16 改版缩水**：旧 $20 档「250 积分/**日**」→ 新 Shred Classic「250 积分/**周**」，**同价缩水约 7 倍**；Bundle 砍 60–80%；评分降至 **1★**。只有认 DS-V4.1-Flash 低价或 Prism-Flash 的人才值得考虑低价档。
  2. **两个待核**：① 三个定价入口均为 JS 空壳，**Shred 五档与 Prism 价格未获官方页复核**；② docs Plans 表已不列 Free 档，App JS 出现「Shred subscription is being deprecated」→ **Free 档与 Shred 存续性存疑**。

---

<a id="32-deepaideepaicom-避坑数据可售卖给第三方训练-ai--deepai-code-无-api--不退款56--28"></a>

### 3.2 DeepAI（deepai.com）—「⚠️ 避坑：数据可售卖给第三方训练 AI + DeepAI Code 无 API + 不退款」（`50 / 2.5★`）

**官网隐私与条款复核 2026-12-08** ｜ 计量：Theos 每 24h 刷新，不结转；按次扣费（GPT-6.2 Astra ≈50 Theos/次、Claude Opus 5.5 ≈15 Theos/次）；超额将 **`charged overage rates`**（从预付钱包/账单扣费）；承诺「价格永不上涨」，Pro **`Non-refundable`（严格不退款）**，标准年付 75 折（省 25%）。

| 套餐 | 月付 | 年付 | DeepAI Code 每日 Theos |
| :--- | ---: | ---: | ---: |
| **Free** | $0 | — | 250 |
| **Pro** | $9.99 | $89.99（$7.5/月） | 450 |
| **Mega** | $29.99 | $269.99 | 475 |
| **Giga** | $99.99 | $899.99 | 500 |

- **⚠️ `12/08` 隐私条款与定价陷阱实查（现 `50 / 2.5★`）**：
  1. **数据授权第三方训练与出售（默认开启需手动退出）**：[Privacy Policy](https://deepai.org/privacy-policy) 明文授权可将用户输入数据**许可（licensed）给第三方用于训练 AI 模型**，并涉及定向广告与“共享/出售（sharing/selling）”条款；Free 档含广告且非私密会话。
  2. **编程不含 API & 超额扣费 & 不退款**：定价页明确 **`API access ... except DeepAI Code`**（Pro 不给代码功能开放通用 API），超出配额按超额费率收费，且严格 **`Non-refundable`** + 强制个体仲裁。
  3. **档位间编程额度几乎不涨**：从 `$9.99` 到 `$99.99`，每日 Theos 仅 `450 → 475 → 500`，Mega/Giga 纯买图像视频多媒体。
- **黑五活动已结束（12/05 实采）**：`BLACKFRIDAY` 码已下线，回归标准年付口径。

---

### 3.3 黑箱平台预警

> [!WARNING]
> 以下平台因社区差评或稳定性极差，建议远离：
> - **xKiro（2★）**：被指存在降智 / 暗中路由问题。
> - **OpenStarry（1★）**：套餐结构两周内翻改三次，社区反馈「模型造假、额度缩水」。
> - **Wilco（wilco.run，`$59`/`$199` 每 30 天）**：「One coding agent. Three model families. One subscription.」——**单一共享周额度**的 Claude / GPT / Grok 转售代理（非订阅制额度矩阵，无公开倍率表、无开源生态），Starter `$59`（≈1,540 次 Opus/月）、Max `$199`；实体仅 `support@wilco.run`、未披露公司主体。**不在 13 家订阅制评分口径内**，仅作 Claude/GPT 转售代理黑箱预警。
> - **OpusClaude（opusclaude.com，Basic `$68` / Pro `$136` / Flagship `$211`）**：Claude Max/Ultra 的**按人头转售代理**（Max `$100`/Ultra `$200` 官方价转售，年付折合 `$61`/`$122`/`$190`），非订阅额度池、无倍率透明表，实体未披露。**不在 13 家订阅制评分口径内**，仅作 Claude 转售代理黑箱预警。

---

<a id="34-openkodoopenkododev-避坑观察恢复评分-42--21"></a>
<a id="34-openkodoopenkododev-避坑观察恢复评分-42--21中立定性--风险提示"></a>

### 3.4 OpenKodo（openkodo.ai）—「⚠️ 避坑观察：评分 `54 / 2.7★`（`01/02` 公开新加坡实体 `GRAEVO` 重评 `48→54`，稳定性仍 `2/13`）」

<a id="openkodo-2026-12-26"></a>

**12/26 套餐复核（公开口径，非账户实测）。** [定价](https://openkodo.ai/pricing) 的 Lite / Go / Pro 并发为 **`3 / 6 / 12`**，[FAQ](https://openkodo.ai/docs/faq) 仍为 **`5 / 15 / 30`**，两者不能同时作为同一账户的有效上限，未核实生效批次或老订户是否保留。月池及 `15%/30%` 固定窗口未见改变；[标准 1214、新旧 Eco 与 Hy4.1 的对照](../openkodo-models.md#openkodo-2026-12-26-allowances)不相加。

- **区域与续订**：[12/25 官方](https://x.com/OpenKodo/status/2136297896152863196)称部分地区新订阅暂停，恢复日期未定；到期重新开通是否可用看原账户，不能按已确认可续订处理。[12/26 说明](https://x.com/OpenKodo/status/2136632352067744180)继续警告多账号与转售。
- **重置**：[12/25 公告](https://x.com/OpenKodo/status/2136347112334033236)称活跃订户的周使用量归零，是一次活动，不是月池/5h 扩容，未验证个人账户。自部署灰度、恢复速度和“平台不训练”均不是全链路 ZDR 证明。

**12/24：并发调整计划，不是新上限。** [上游容量公告](https://x.com/OpenKodo/status/2135785774461382846)称 1214 上游满载，部分请求变慢，拟降低套餐并发，未给出新数值或生效日期。[后续说明](https://x.com/OpenKodo/status/2135786899457679662)称同一供应商也影响 Eco、Hy 和视频，1214 已经由其他供应商恢复；未逐条验证其他路线。[12:23（北京）自部署公告](https://x.com/OpenKodo/status/2135954561810698272)仅为分批灰度，不证明某个请求一定命中自部署或零留存。[定价页](https://openkodo.ai/pricing)当时列 Lite / Go / Pro 并发 `5 / 15 / 30`，不是保证可跑满的吞吐量。

> **OpenKodo Claude 5.6**：[Sonnet 公告](https://x.com/OpenKodo/status/2135290998188372368)仅确认全档可访问，未公布各档内含额度或实际扣费。[Opus 公告](https://x.com/OpenKodo/status/2135232989382803815)单列 8 折至 `12/25`（未给具体时刻），输入/输出 `$3.20/$16` 每百万 token；Pro / Max / Ultra 的 Opus 额度沿用 5.5，不外推到 Sonnet。
**个人订阅使用范围（12/18 核对）**：[条款 §2、§4](https://openkodo.ai/legal/terms)允许个人独立完成客户委托的工作，不允许团队共用账号或密钥、分发密钥或搭建公开或收费中转。团队多人共享与个人为自己的任务调用多个 agent 是不同情形；后者仍受套餐并发和用量限制。

> [!CAUTION]
> **⚖️ 2026-12-14 中立恢复评分：`42 / 100`（`2.1★` · ⚠️ 避坑红榜，介于 `DeepAI 50` 与 `Charm Hyper 33` 之间）**
> - **客观可取处**：`12/13–12/14` 目录维持在 `46` 款、新增 `Lite $4.99` 与 `Ultra $500` 档位；国内轻量开源系（`DS Flash` 周末 `0.49×`/周一 `0.98×`、`hy4-flash` `1.00×`、`glm-5.3-flash` `1.27×`）实测相对稳定，且 `muse-ember-1.1` 当时实测 `0 micros`（`12/16` 已标仅钱包）。
> - **核心风险扣分（`杠杆 20/35 + 透明 2/18 + 稳定 2/13 + 覆盖 8/12 + 生态 7/12 + 合规 3/10`）**：① **阴阳账单与高倍暗扣**：`12/14 09:32` 实测 `gpt-6.2-astra` 仍扣 **`10.00×`**、`gpt-6.3-astra` **`5.24×`**、`gpt-6.2-sol` **`5.88×`**（后台显示与实扣不符）；② **硬限额与波动**：`allowances_enforced: true` 且 `12/12` 落地老订户续费砍额、`gpt-6-luna` 持续 `404`、官网（38款/GPT Pro起）与接口（46款）打架、CLI 与 API 重置口径当时冲突（现已一致）；③ **合规空白**：至今未公开注册公司实体与 ZDR 契约。仅建议轻量开源按需低门槛试水，重度与旗舰主力切勿依赖。

**12/17 购买与续订提醒**

- **付款**：[官方已暂停 Amex 付款](https://x.com/OpenKodo/status/2133426976715325825)，未公布恢复日期。使用 Amex 自动续费的用户应先核对付款方式，不要把支付限制当成套餐停售。
- **中国新用户**：[官方预告将暂停接收来自中国的新用户](https://x.com/OpenKodo/status/2133449284045713689)，未公布生效时间。官方称现有用户不受影响，但没说明订阅到期后重新开通是否按新用户处理。
- **速度与套餐**：[官方回复](https://x.com/OpenKodo/status/2133468198276366437)中的「200+」指生成速度，不是中国用户的首字延迟（TTFT）实测。[关于 Fast 的回复](https://x.com/OpenKodo/status/2133413458351997421)提到 VIP 节点，但未见正式套餐或价格，不能按已上线权益选购。

**12/22 实时复核（`api.openkodo.dev/api/public/plans` & `pricing`）**
- **团队版上线**：[openkodo.ai/pricing](https://openkodo.ai/pricing) 横幅官宣 **`OpenKodo Team` 上线——`$29.9/席`**，主打更高周限额与并发。
- **套餐池新增与回调**：`Pro` 新增 **`claude-opus-5-6`（`$40/月`·5h `550`/月 `580`）** 与 **`claude-sonnet-5-6`（`$50/月`·5h `1,100`/月 `1,400`）**（与 `5.5` 并存）；**`muse-ember-1.1` 重回 `Go`（`$20/月`）与 `Pro`（`$40/月`）池**。当前档内模型数：`Lite 7` / `Go 12` / `Pro 20` 款。

**12/16 套餐复核** ｜ [12/15 调整公告](https://openkodo.ai/announcements/plan-upgrade-2026-12) · [官方计费](https://openkodo.ai/docs/billing#usage-allowance) · [模型明细](../openkodo-models.md)。下表是新规下单用 Flash `1017` 或 `1214` 的最高等效用量，不是钱包余额。

| 套餐 | 月付 | 年付 | 月度池 | 5h 上限 | 周上限 | Key | 并发 | 模型限制（单用月上限） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Lite** | $4.99 | $49.90 | $60 | $9 | $18 | 5 | 5 | GLM-5.3 Flash `$45`、GLM-5.3 `$35`、V4 Pro `$5` |
| **Go** | $9.90 | $99 | $120 | $18 | $36 | 10 | 15 | M4 `$40`、Haiku / Luna 各 `$25`、Eco `$20`、V4 Pro `$15`；无 GPT 旗舰 |
| **Pro** | $19.90 | $199 | $250 | $37.50 | $75 | 20 | 30 | M4 `$80`、Sonnet `$50`、Astra 6.2 / 6.3 各 `$45`、Opus / Eco 各 `$40` |

- **窗口与混用**：新规的 5h / 7 天分别为月池的 `15% / 30%`。Go 旧规为 `$100/月、$25/5h、$50/7天`；`12/16` 早间记录的 `$120 / $20 / $30` 是过渡快照，晚间复核为 **`$120 / $18 / $36`**。各模型按比例共用；例如 M4 用掉 `$20` 即半池，Flash 最多还剩 `$60`。窗口按套餐起点分段重置，不是任意连续 7 天。
- **存量订户**：Lite / Go / Pro 不操作则当期保留旧规，下次月度重置（含年付）自动切换。主动切换后 Lite / Go 即加 `$20`，收紧的单模上限和 5h / 7 天窗口从确认时在剩余月额度内重新计算。Max / Ultra 停止公开新购，现有有效订户可正常续订，含到期后 7 天宽限。
- **目录不等于套餐权益**：12/16 [套餐接口](https://api.openkodo.dev/api/public/plans)早间 46 款，晚间 45 款，晚间未列 FlashX 和 Ember 1.1。12/17 [模型目录](https://openkodo.ai/models)仍列 Ember 1.1（每百万 Token 输入 `$0.07`、输出 `$0.35`）。[官方公告](https://openkodo.ai/announcements/plan-upgrade-2026-12)写明限免后仅按 1:1 钱包计费，与[仓内 Go 实测](../openkodo-models.md)的 `402 wallet_required` 一致。
- **钱包与超额转付**：钱包按量、无套餐窗口、并发 60。可选的 Wallet Overflow 是套餐内模型触及上限后转用钱包；关闭它不会让仅钱包模型改扣 Go 额度。

<details>
<summary><b>🕒 展开查看：12/07–12/15 旧套餐、目录与实测（不适用新上限）</b></summary>

> **12/15 套餐变动**：[09:00（北京）公告](https://x.com/OpenKodo/status/2132642004568051967)确认 `1214` 从仅钱包改为全套餐可用，列出 Lite / Go / Pro 等效 `$40 / $100 / $250`，不另赠。Max / Ultra 未列此模型金额，且此前[已预告拟停售](https://x.com/OpenKodo/status/2132486061305831505)，官方称现有订户不受影响；未公布日期和续订细则。下表及实测保留原日期，不作为 `1214` 扣费依据。

**实测 2026-12-14 09:32 · 套餐页复核 2026-12-13** ｜ 数据源：`api.openkodo.dev/api/public/plans`（`allowances_enforced: true`、`plan_promo: Max 20% off` 至 `12/31`）及实测 API 扣费。

**计量**：套餐内按月度池 + **`model_allowances` 单模型硬上限** + 隐含暗倍率扣减（`round(单次基准费用 × 倍率)`）；超单模型上限或无权限直接返回 `402 wallet_required`；全部 `24` 款视频不计入套餐。

> **12/11 核对官方生效口径**：[12 月计费条款](https://openkodo.ai/docs/billing#changes-in-december-2026)载明，视频自 **12/06** 起所有账户只扣钱包；图像改扣钱包，以及 DeepSeek V4 Pro、GLM-5.3 FlashX、GPT / Claude 旗舰月上限下调，对老订户在 **12/12（含）以后首次续费**时生效。条款未给时刻和时区，不替代下方历史实测。
>
> **12/12 官方 CLI**：`ok usage --percent` 可查套餐月度、5h 与 7d 用量。窗口重置描述与 API 文档冲突，详见[附录口径](../openkodo-models.md#5-更新与巡检提示)；不视作套餐加量或历史计费异常已修复。
>
> **12/14 并发与速度**：[官方确认](https://x.com/OpenKodo/status/2132175400457617774) Muse Ember 1.1 限单并发，未说明按账户还是 Key。[Hy4 Flash](https://x.com/OpenKodo/status/2132307632543375688) 总流量由约 `2,000` 升至 `6,000+ RPM`，不是个人限额；[后续称速度改善](https://x.com/OpenKodo/status/2132351770487878019)，不代表已取消限流。[状态页](https://openkodo.ai/status)按 UTC 每 3 小时汇总近 7 天，暗绿表示无样本；首字延迟及首字后生成速度为中位数。
>
> **12/13 Astra**：[套餐页](https://openkodo.ai/pricing)标半价至 `12/15`（时刻、时区未公布），[计费页](https://openkodo.ai/docs/billing)注明 Max / Ultra 可锁当期，GPT 旗舰从 Pro 起；[接口快照](../openkodo-models.md)另列 Go 额度，不能据此确认 Go 可用。

> **12/17 10:32 接口复核（`12/16 08:22Z` 更新）**：公开接口仅列 Lite/Go/Pro，Max/Ultra 已不在接口内，`plan_promo` 为 `None`；Lite 5h `$9`/周 `$18`、Go 5h `$18`/周 `$36`/并发 `15`、Pro 5h `$37.5`/周 `$75`/并发 `30`，月池不变。**`muse-ember-1.1` 在 Go 已返回 `402 wallet_required`（仅钱包付费），不再免费**。下表为早期快照，以此条为准。

| 套餐 | 月付 | 年付 | 月度池 | 5h 上限 | 周上限 | Key | 并发 | 模型限制（前四档 `12/07` 实测；Ultra `12/13` 官网） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Lite** *(新增)* | $4.99 | **$49.90** | $40 | $10 | $20 | 1 | **5** | 硬限额生效，仅基础开源模型 |
| **Go** | $9.90 | **$99**（$8.25/月） | $100 | **$25** | $50 | 3 | **20** | ❌ **踢出 GPT 三款 + FlashX（`402`）**；M4 砍至 **$15**；Haiku `$20`（`4.69×`） |
| **Pro** | $19.90 | **$199**（$16.58/月） | **$250** | **$50** | $100 | **20** | **40** | ⚠️ **主力上限暴砍 `67%–88%`**：Opus/Sonnet `$25`、M4 `$30`、Astra `$25`、FlashX `$25` |
| **Max** | **$99.00** | $990 | **$1,250** | $400 | $625 | 100 | **200** | `coming_soon: false`（首促 `20% off` 至 `12/31`）；原四档仅 Max 含 `Fable 5.2`（`$125`） |
| **[Ultra](https://openkodo.ai/pricing)** | **$500** | 待核 | **最高 $6,250** | $2,000（折算） | $3,125（折算） | 250 | **500** | Flash 1017 / Hunyuan 4 Flash `$6,250`；Flash Eco `$2,500`；GLM-5.3 `$4,375` |

> **Ultra 与 Max** 的 `5h / 7d` 窗口均为各模型月上限的 `32% / 50%`。表中 Ultra 按最高档折算，不是额外余额；不同模型按比例共用同一池。Max 首月折扣与 Astra `$250` 上限不外推到 Ultra。

> [!WARNING]
> **⚠️ `2026-12-07 01:13` 实测暗倍率与权益暴跌明细**
> - **Go 档残废（`402 wallet_required`）**：`gpt-6.2-astra` / `sol` / `gpt-6.1-terra` 恢复 `7.2×` 原价（`$8/$40`、`$2/$10`、`$1/$5`）并从 Go 档踢出；`glm-5.3-flashx` 同步踢出 Go 档；`MiniMax-M4` Go 上限暴砍 **`-85%`（`$100 → $15`）**。
> - **Pro 档硬上限暴砍 `67%–88%`**：`Claude Opus/Sonnet 5.5` `$210 → $25`（`-88%`）、`MiniMax-M4` `$250 → $30`（`-88%`）、`GLM-5.3-FlashX` `$175 → $25`（`-86%`）、`GPT-6.2 Astra` `$75 → $25`（`-67%`）。
> - **暗倍率反弹**：重新上架的 `claude-haiku-5-5`（标价 `$0.10/$0.50`）实测 **`4.69×`**（真实 **`$0.47/$2.34`**）；`MiniMax-M4`（`$0.80/$3.10`）实测 **`1.44×`**（真实 **`$1.15/$4.46`**）；`Flash Eco` 涨至 `$0.30/$1.20`（谷时 `0.47×`）；`GLM-5.3-Flash` `1.31×`；`hy4-flash` 谷时 `0.78×`。
> - **全部 `24` 款视频移出套餐**：`Kling 6`、`Vidu 10`、`Wan 2` 与 `HappyHorse/H3` 全部标为 `wallet_only: true`。

- **公开目录与接口分开统计**：[12/15 目录](https://openkodo.ai/models)列 `39` 款（`12` 聊天 + `3` 图像 + `24` 视频）；`12/15 10:35` 接口快照另列 `47` 款，12/14 历史快照与历史实测倍率见 [附录](../openkodo-models.md)。

</details>

![OpenCode Go vs OpenKodo 变更频率与透明度全景对比](../assets/opencode-vs-openkodo.svg)

---

<a id="35-freebufffreebuffcom-避坑无-zdr--广告画像--人工审查--数据可售卖58--29"></a>

### 3.5 FreeBuff（freebuff.com）—「⚠️ 避坑：无 ZDR + 广告画像 + 人工审查 + 数据可售卖」（`54 / 2.7★`）

> [!CAUTION]
> **⚠️ `2026-12-08` 隐私条款与服务条款实查（现 `54 / 2.7★` · 移入避坑专区）**：免费层虽达 `30h/天`，但 [Privacy Policy](https://freebuff.com/privacy-policy) 与 [Terms of Service](https://freebuff.com/terms-of-service) 包含极重度的代码隐私与数据变现条款——**任何商业代码、密钥或闭源项目严禁使用**。

**复核 2026-12-14** ｜ 计量：**小时**（1 session = 1 小时、会话内消息无限；3 倍率模型 1 小时扣 3 小时）；每日额度本地午夜重置，不结转；广告（标 Sponsored）支付模型成本。`2026-12` 更新明确以 **`DeepSeek V4.1 Flash`**（1M 上下文）为默认免费无限量模型（搭配 `Solar Pro 4` / `Solar Mini 4.5` / `Gemini 3.1 Flash Lite`），并已扩展至 macOS/Windows/Linux 桌面端、浏览器 `/app`、Website Builder（免费托管最多 6 站）与 iOS/Android 客户端。

| 套餐 | 月价 | 每日补充额度 | 月赠 |
| :--- | ---: | ---: | ---: |
| **Free** | $0 | **30 小时**（DS-V4.1-Flash 约 15h/日，或 Fast 10h） | — |
| **Starter** | $8 | 50 小时 | 30 小时 |
| **Plus** | $25 | 80 小时 | 50 小时 |
| **Pro** | $60 | 130 小时 | 100 小时 |

- **⚠️ `12/08` 实查四大隐私与风控雷区**：
  1. **广告精准画像包含代码/输入与行为信号**：条款明文使用 `Prompt and Project Data` 结合击键、鼠标/指针及窗口焦点（`typing, pointer/focus`）进行上下文广告投放。
  2. **连接 GitHub 仓库含人工代码评估**：授权连接 GitHub 仓库触发 `Codebase Evaluation` 功能时，明确允许人工审查。
  3. **VPN/特定区域限用 `AI Training` 模型且数据可出售/授权**：检测到 VPN 或特定区域仅限制使用高消耗 `4–5h/天` 且走 `AI Training` 通道的模型；所收集数据**可被授权（licensed）或出售（sold）给第三方**；另触发 Didit 身份证件 + 人脸核验锁定。
  4. **动态限流与随时中断**：无 token 费率表，额度受服务器负载动态调整；Fair-use 可在未用完配额时单方面暂停会话。
- **历史模型档位留存**：付费解锁 GPT-6 Luna、Claude Haiku 5.5、Muse Spark 1.3 / Ember、GPT-6.1 Terra（Promotional 1h/日）；促销行 `DeepSeek V4.1 Flash Efficient（51 hrs）`；`Unlimited` 区 5 款为 `Beam 1.0 / Nemotron 3.5 Lightning / Glyph Cluster / Solar Pro 4 / Solar Mini 4`；**11/3 前创建的老账号**保留历史模型至下线。

---

<a id="36-freemilkfreemilkai-避坑无-zdr--默认商业授权训练--可构成数据出售--广告追踪55--28"></a>

### 3.6 FreeMilk（freemilk.ai）—「⚠️ 避坑：无 ZDR + 默认商业授权训练 + 可构成数据出售 + 广告追踪」（`55 / 2.8★`）

> [!CAUTION]
> **⚠️ `2026-12-15` 隐私政策与服务条款实查（`55 / 2.8★` · 列入避坑专区）**：`Milq Inc.` 运营的免费移动端（iOS/Mac）AI 编程 Agent（App Store `id6767423666`），以 `$0` 广告赞助与 `00:00 UTC` 日刷额度（含 Opus 5.5、**DeepSeek V4.1 Flash `1214`**、GLM 等，支持自带 OpenAI 订阅）为卖点，但 [Terms of Service](https://www.freemilk.ai/terms) 与 [Privacy Policy](https://www.freemilk.ai/privacy-policy) 包含重度数据变现与训练条款——**严禁传入任何商业代码、密钥或闭源项目**。

- **⚠️ `12/15` 实查四大隐私与风控雷区**：
  1. **Coding Sessions 默认对外商业授权训练**：Terms 明文约定可将编码会话向第三方合作伙伴商业授权用于评估、开发和训练 AI 模型，且允许上游模型商保留并用于训练（*"lets model providers keep and use the requests"*）。
  2. **可构成数据“出售/共享（Sale）”且 Opt-out 不溯及既往**：Privacy Policy 明确写明在适用法律下该授权可构成个人信息的出售或共享；即便后续选择退出（Opt-out），**此前已授权的 Coding Sessions 与已训练模型不受影响**。
  3. **广告追踪与上下文广告**：网站内嵌 `trygravity.ai`（`gr-pix.js`）广告像素，并明文向广告合作方提供相关上下文用于投放广告。
  4. **高阶模型耗额黑箱且无外部 API**：`Thirsty models`（如 Opus 5.5）消耗每日额度极快但未公开倍率表；仅限 iOS/Mac 客户端内使用，不提供外部通用 CLI API Key。

---

## 四、海外新兴高性价比 Coding / Agent 订阅（4 家在售 + Chutes 停售归档）

> **复核 2026-12-08（官方隐私与计费条款深挖更新）**：本节追踪海外开发者社区高频使用的 4 家在售开源/无速限方案（**Synthetic / Kilo Pass / Ollama Cloud / NanoGPT Pro**）；原 **Chutes.ai** 已全面停售月付订阅制，以下保留停售归档说明。

| 平台 | 综合评分 | 核心档位与价格 | 计费与额度机制 | 核心优势 | 注意事项 / 边界（含 `12/08` 实查） |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[Ollama Cloud](https://ollama.com/pricing)** | **78 / 3.9★** *(原 82)* | **Free `$0`** · **Pro `$20/月`**（年付 `$200`）· **Max `$100/月`** · **Team `$500/月`**（`12/07` 官网实采） | 取消旧版 session/weekly 限额，改按**月度美元额度池**（Pro `$60` / Max `$300` / Team `$1,000`，`3×`/`2×` 杠杆），不结转；超额平滑切 PAYG；`Off-Peak`（非工作日 UTC 12–18 点及周末）**DS 4.1 Flash (`1017`/`1214-cloud`) / V4 Pro 半价** | **严格 ZDR（美欧 NCP 托管，不记录不训练）** + 本地无限免费混合；覆盖 `GLM-5.4`、`DS 4.1 Flash (1017+1214)`、`Kimi K3.1 Pro`、`Ergo` 等 `26` 款开源模型 | 仅开源模型（无 Claude/GPT）；Pro 仅 **`3` 并发**（Max/Team `10` 并发）；Fast mode 尚在 `coming soon`；云端部署精度待核 |
| **[Kilo Pass](https://kilo.ai/pricing)** | **78 / 3.9★** *(原 82)* | **Starter `$19/月`** · **Pro `$49/月`** · **Expert `$199/月`** | 1:1 转为付费 credits + **连续订阅额外赠最高 40%–50% bonus**（如 `$19` 最高可用 `~$26.60`） | **无日/周/月速率限制**；通吃 Kilo IDE/CLI/Gateway 500+ 模型按官方刊例扣 | 收 **`5%` 手续费**；加赠呈月度阶梯爬坡，**每月赠额当月过期**，付费本金有效期 `12` 个月 |
| **[Synthetic](https://synthetic.new/pricing)** | **77 / 3.9★** *(原 80)* | **Go `$9/月`** · **Standard `$30/月`** · **Big `$90/月`** · **Bigger `$300/月`**（`12/11` 复核） | 周刷新主配额 + 渐进慢速再生（**每 `~202 分钟` / 3.4h 仅恢复 `+2%`**）+ 5× 并发；超额切 API 计费 | 专为编程 Agent 优化；含 Web Search API 与私有托管集群 | ⚠️ **隐私页实写最长 `14 天` 日志留存**（非绝对 0 秒 ZDR）；再生速率慢；Terms 页 JS 未公开实体；无闭源旗舰 |
| **[NanoGPT Pro](https://nano-gpt.com/subscription)** | **68 / 3.4★** *(v1.1)* | **Pro `$12/月`**（原 `$8/月` 已调价，`12/11` 复核） | 每周 **60M 输入 token** 开源模型池 + 每日 100 张图 + 其它文本模型 5% 折扣 | 周配额总量较大，支持法币/加密货币免门槛支付 | ⚠️ **`Cached input counts in full`**（缓存输入全额吃额度）；**`18` 款模型按 `2×` 双倍消耗**（含 `GLM 5~5.4` / `DS V4 Pro` / `MiniMax M4` / `Tencent Hy4` / `Kimi K2.7 Code` / `K3.1 Pro Abliterated`）；**手动指定特定供应商自动切回 PAYG**；无闭源旗舰（`12/24` v1.1 复评 `74→68`） |
| ~~**[Chutes.ai](https://chutes.ai/pricing)**~~ | **— / ⚫ 停售**<br/><sub>(原 75)</sub> | ~~Plus `$10` / Pro `$20`~~ → **纯 PAYG** | **已停止全部月付订阅制**：官网已改标 *“Pay per token. No subscription, no minimum, no markup.”* + GPU 按秒计费 | 仍保留 TEE 硬件级隐私去中心化按量推理 | 已无固定月费订阅套餐，移出订阅榜（仍可作按量备用源） |

### 4.1 Ollama Cloud（ollama.com）— 套餐详表与 Coding 客户端兼容

> **官网复核 `2026-12-07 18:34`** ｜ 取消旧版 session / weekly 限额，现已全面切换为**月度美元额度池**（不结转；耗尽按同价 PAYG 余额平滑接续；90% 用量邮件提醒）。支持 **OpenAI / Anthropic 兼容端点** 与 **`ollama` CLI / Claude Code / Codex / OpenCode / Cline** 等主流编程客户端，且可与本地免费模型无缝混用。

| 档位 | 月付 | 年付 | 月度云端额度 | 杠杆率 | 并发上限 | 核心权益 |
| :--- | ---: | ---: | ---: | :---: | :---: | :--- |
| **Pay as you go** | `$0` | — | 按量充值扣费 | `1.0×` | `3` 路 | 本地模型永久免费无限；无服务费 |
| **Pro（推荐）** | `$20` | `$200`（`$16.67/月`） | **`$60`** | **`3.0×`** *(年付 `3.6×`)* | `3` 路 | 解锁更大 Pro 模型；Fast mode（`coming soon`） |
| **Max** | `$100` | — | **`$300`** | **`3.0×`** | **`10` 路** | 面向多 Agent 并发；最新模型抢先体验 |
| **Team** *(Early access)* | `$500` | — | **`$1,000`** *(全员共享)* | `2.0×` | **`10` 路** | 无限成员、独立团队账号切换、集中账单与优先支持 |
| **Enterprise** | 定制 | 定制 | 定制 | — | 定制 | 模型权限控制、单用户/Key 预算上限、专属 Slack 支持 |

- **全量 `26` 款云端模型单价（含 `DS 4.1 Flash / V4 Pro` Off-Peak 半价）**见 👉 **[models-matrix.md §6](./models-matrix.md#6-ollama-cloud26-款云端模型全量单价表含-off-peak-半价)**。

### 4.2 榜外观察（12/14 · 不计入评分）

| 平台 | 月付与额度 | 计量 / 风险 |
| :--- | :--- | :--- |
| [**dl.new**](https://dl.new/pricing) | Standard：Starter / Plus / Max `$7 / $20 / $60`，每周约 `62M / 300M / 1B` DeepSeek V4.1 Flash 等效 tokens；Plus / Max 另有 Kimi `1.5M / 4M` | 周一 `08:00`（北京）重置，不结转。DeepSeek / Hy4 / GLM 共享周池，按 `1× / 0.667× / 3.33×` 扣。标称量假设缓存输入占 `95.5%`，缓存只计 `2%`，其余全计；[安全摘要留 90 天，上游可能训练](https://dl.new/privacy) |
| [**Zro · MoonMath**](https://zro.moonmath.ai/docs/plans) | Pro / Max / Ultra `$20 / $60 / $100`，月池 `$40 / $120 / $200`；`2026/10` 调整前持续订阅者 Pro / Max 保留 `$60 / $300` | [搜索与抓取](https://zro.moonmath.ai/pricing)另按次扣同一池；付费请求不训练、不留正文（短时缓存除外），免费日池不适用 |
| [**DevPass · LLM Gateway**](https://devpass.llmgateway.io/pricing) | Lite / Pro / Max `$29 / $79 / $179`，月池 `$58 / $158 / $358`，续订最多结转 `$29 / $79 / $179` | [按当期额度（含结转）计算](https://docs.llmgateway.io/learn/model-categories)：全模型 24h 上限 `8% / 9% / 10%`；高价模型（公开折后每百万输入 ≥$5 或输出 ≥$15）另限 `10% / 12% / 15%`，首个高价请求起算 7 天。Reset Pass 只重置周限；开启 PAYG Overflow 且有余额时，触限后可继续扣余额。[条款](https://devpass.llmgateway.io/legal/terms)：仅限个人通过获准工具交互式开发，不含 API 自动化、定时研究或模型评测；符合账单后台资格的付款须在 14 天内申请退款，且当期月池（含结转）用量严格低于 `10%` |

---

## 五、12 家在售订阅 + 2 家移出/停售主体与合规安全档案

> **口径说明**：严格依据各平台官网 `Terms` / `Privacy` / `About` 实采披露；未公开具体公司实体的，结合社区公开考证标注「未公开 / 社区考证待核」，绝不编造。

| 平台 | 归属阵营 | 注册主体（官网/考证） | 上游资源渠道 | 运行合规与数据安全 |
| :--- | :--- | :--- | :--- | :--- |
| **OpenCode Go** | 海外开源生态（原 SST） | **`Anomaly Innovations, Inc.`**（美国特拉华/旧金山） | 官方 API + 主流开源推理云直连 | Stripe 合规收款；⚠️ **`2026-10` 发生 Console `1.4%` Key 泄露、含部分训练/55天留存模型、DeepSeek ZDR 逐月续签、有误封续费与缓存问题报告** |
| **OpenDesign** | 国人出海（上海 VC 背书） | **`Powerformer, Inc.`**（创始人黄巍 Tom Huang，前飞书团队；同系 Refly.ai，获金沙江/高瓴投资） | 多模型聚合路由 | 提供完整简体中文站与跨境收款；客户端开源，有明确 VC 与实体背书 |
| **Synthetic** | 海外独立团队 | **未公开具体实体**（Terms 页 JS 渲染，待核） | 私有托管 + 开源模型推理集群 | 宣称不训练，但隐私页允许最长 **`14 天` 日志留存**（非 strict 0s ZDR） |
| **Atlas Cloud** | 华人出海 / 海外实体 | **`Atlas Cloud AI Inc.`**（美国纽约 `1540 Broadway`） | 自建 / 合作开源推理云（17 款） | 倍率表与条款全公开，透明度极高 |
| **Kilo Pass** | 海外商业实体 | **`Kilo Code Inc.`**（美国） | 60+ 官方与推理提供商（500+ 模型） | Stripe 合规收款；按刊例价 1:1 扣费（充值收 5% 手续费） |
| **Ollama Cloud** | 海外知名开源实体 | **`Ollama Inc.`**（美国） | 美欧 NVIDIA Cloud Providers (NCPs) 原生权重托管（26 款） | **严格 ZDR（不记录不训练）**，支持本地免费无限 + 云端平滑切换 |
| **NanoGPT Pro** | 海外商业实体 | **`NanoGPT LLC`** | 直连各大官方 + 开源推理节点 | 支持法币与加密支付；注意缓存全额计数、`17` 款模型双倍扣量、指定节点走 PAYG |
| **CodingPass** | 海外 / 独立第三方 | [NewRate LLC](https://codingpass.ai/terms)（美国怀俄明州；无公开 SOC 2 报告） | 官方 API / 第三方转售通道 | ⚠️ [隐私条款](https://codingpass.ai/privacy)：日常不存请求正文，安全、滥用或账单争议调查可暂存相关请求，调查结束删除，未公布固定最长时限；用量元数据 `13` 个月，上游另按各供应商条款。另据条款，**非欧盟区默认开 OpenAI 广告像素传邮箱哈希/订单**；[付款后 14 天内且首月用量 ≤5% 可申请退款](https://codingpass.ai/refund-policy)，无个人 PAYG 充值 |
| **Chutes.ai** *(⚫ 已停订阅)* | 海外商业实体 | **`Chutes Global Corp.`** | 去中心化算力网络（Bittensor 生态） | 硬件级 TEE 隐私推理；**已取消全部月付订阅，仅存按量与 GPU 按秒** |
| **CommandCode** | 海外创业公司（VC 支持） | **`Langbase, Inc.`**（美国旧金山/特拉华） | 多模型聚合路由 | Stripe 合规收款；⚠️ **Terms 只保 `1:1` 含“赠额随时可撤/不结转/不退款/JAMS仲裁”**，加收 `+ processing fee`、`/internal/usage` 失真、缓存失效暴扣、下午延迟 |
| **FreeBuff** *(⚠️ 避坑)* | 海外创业公司（YC 孵化） | **`Freebuff, Inc.`**（美国，Codebuff 团队） | 广告补贴 + 推理网关 | ⚠️ **无 ZDR / 极高隐私风险**：Prompt+击键用于广告、`GitHub` 含人工审查、VPN 切训练且数据可授权/出售、人脸核验 |
| **DeepAI** *(⚠️ 避坑)* | 海外老牌商业实体 | **`Deep AI, Inc.`**（美国，2016 年创立） | 自研 + 第三方旗舰 API | ⚠️ **条款风险**：可授权第三方训练 AI 与定向广告/出售、`Code` 不含 API、超额另计费且不退款 |
| **Charm Hyper** | 海外知名开源厂商 | **`Charmbracelet, Inc.`**（美国） | 自研路由 Prism + 开源推理 | 实体正规，但 10.16 缩水 7 倍且 Shred 存续性待核 |
| **OpenKodo** *(⚠️ 54/2.7★)* | 新加坡私人有限公司（`12/31` 条款正式公开） | **`GRAEVO TECHNOLOGY PTE. LTD.`**（新加坡 **`UEN: 202611211W`**；平台 `0-day` ZDR，上游政策各异） | 火山引擎 / 腾讯云 / AWS | ⚖️ **54 / 2.7★ 避坑观察（`01/02` 重评 `48→54`）**：公开新加坡实体与平台 ZDR（`合规 3→7`、`透明 8→10`），窗口收紧至 `5h 10% / 7d 25%`，**稳定性仍硬伤（`2/13`）** |

---

## 六、扩展生态：API 网关与去中心化算力背景核查（9 家参考）

> 以下 9 家以按量 API 网关 / 算力撮合为主（其中 `Cindy`、`OpenScale`、`DeepRelay` 另已推出包月方案，详见[第七节](#七海外-ide--agent--多模型扩展订阅24-家并入轨道一)），常作为订阅制之外的 **ZDR 备用底座或本地客户端（BYOK）** 使用，特附背景与风控核查：

| 平台 | 归属阵营 | 注册主体 / 创始人 | 核心供应链 / 社区特征 |
| :--- | :--- | :--- | :--- |
| **Cindy** (`cindy.app`) | 100% 上海团队 | **上海心动公司**（XD Inc.，港股 `02400`，CEO 黄一孟），海外 `XD Entertainment Pte. Ltd.` | `makecindy/cindy` 开源，原生集成微信/飞书/钉钉/企微；桌面端支持纯本地 BYOK |
| **OpenGateway** (`opengateway.ai`) | 纯海外（韩国） | **Sionic AI**（韩国首尔企业级 AI 初创，CEO Koh Seok-hyun） | 主打底层推理内核加速，海外合规主体 + 严格 ZDR 首选之一 |
| **Infron AI** (`infron.ai`) | 华人联创（美国实体） | 美国注册公司，联创 **Lawrence Xu** & **Andrew Zheng** | 阿里云国际站公开客户案例，独立第三方 ZDR 审计清晰 |
| **OpenScale** | 纯海外（印尼） | **Gery Nugraha**（YC S22 校友，Latent Space 联创） | 印尼及东南亚开发者背景，海外合规主体透明 |
| **Token Harbor** (`tokenharbor.ai`) | 新加坡新设壳（疑似出海） | **`TH TECHNOLOGY PTE. LTD.`**（新加坡 UEN `202630148W`，2026 年新注册） | 同时运营 `rudder.chat`，走新加坡 PayPal 结算，未披露自然人创始人 |
| **DeepRelay** (`deeprelay.ai`) | 仅披露空壳主体（偏中文圈） | 特拉华州 **`Deeprelay, Inc.`**（无自然人创始人信息） | 在 Linux.do 等中文社区推广活跃 |
| **MartLLM**（原 UberLLM） | 纯海外（美国） | 特拉华州 **`MartLLM, Inc.`** | 北美 C2C/B2C 算力撮合市场 |
| **Numes AI** (`numes.ai`) | 纯海外（美国） | **`Floating Point Systems, Inc.`** | 支持比特币闪电网络（Lightning）结算的去中心化撮合市场 |
| **Fortytwo** | 纯海外（东欧/北美） | Co-founder & CEO **Ivan Nikitin** | 主打多小模型共识推理（Swarm Inference） |

> [!TIP]
> **风控 3 条直接启示**：
> 1. **有实体背书的国内大厂/VC 团队**（如 `OpenDesign / Powerformer`、`Cindy / 心动网络`）跑路风险极低；
> 2. **未披露实体的个人/小团队中转站**（如 `OpenKodo`）绝不适合大额预充钱包，也严禁传 `.env` 密钥或核心涉密代码；
> 3. **需要海外合规主体 + 严格 ZDR 时**，优先选择 `OpenGateway`（韩国 Sionic AI）、`OpenScale`（YC 背景）或 `Infron AI`（美国实体）。

<a id="62-补充api-网关与专精推理包月方案从-chainllm-迁入"></a>
> **注（从 [ChainLLM](https://github.com/jundestiny-bit/ChainLLM) 迁入归并）**：原 7 家包月方案（`OpenScale Unlimited`、`CoralBricks`、`UplinkSwitch`、`DeepRelay.ai`、`TokenRouter.io`、`Perch AI`、`Cindy`）已完成 `2026-12-16` 官网实时复核并按海外 6 维体系正式并入[第七节](#七海外-ide--agent--多模型扩展订阅24-家并入轨道一)与首页轨道一主榜。

---

<a id="overseas-extended"></a>
<a id="七海外-ide--agent--多模型扩展订阅33-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅32-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅31-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅30-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅29-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅27-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅26-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅24-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅16-家并入轨道一"></a>
<a id="七海外-ide--agent--多模型扩展订阅10-家并入轨道一--2026-12-13"></a>

## 七、海外 IDE / Agent / 多模型扩展订阅（并入轨道一）

> 按海外 6 维体系评判（未核实字段均标注「待核」）。已排除：**GitHub Models**（2026-07-30 退役并入 Copilot/Foundry）、**Roo Code Ext**（2026-05-15 退役，Roomote `$49+`）、**Supermaven**（2025-11 退役）、**OpenHands Cloud / Cerebras Code / SiliconCloud / Traycer AI**（纯 PAYG 为主）、**Perplexity Pro/Max**（API 独立按量）、**Requesty / Portkey / Helicone / Glama**（网关附加费 + PAYG）、**Featherless**（`$25` Chat 严禁编码 Agent，Developer `$50+` 为纯按量）、**Awan LLM**（仅 Llama 3/3.1 8B–70B）、**Helmcode**（`€399/月` 起高客单企业向）、**Standard Thinking**（`standardthinking.ai` `$149/7天`·`$549/30天` 高客单团队向）、**Giotto.ai**（`49.90 CHF/月` 仅自研单 GPU 模型 `Giotto 1`）、**Vora Compute**（`voracompute.com` 检索有 `€9.90/月` Launch Offer + 内存 ZDR，但官网实测多次连接超时 `🔍 待核`）、**Yolo-Auto**（`yolo-auto.com/pricing` `$19–$99/月` 仅 `Qwen3.8-27B`，官网实查全档 `Purchases paused` 暂停新购）、**DeepSeek V4 Hub (`deepseekv4pro.com`)**（仿官方域名第三方套壳，主体/ZDR/倍率全空白警示）、**Lovable**（非开发者编程杠杆低）、**Blackbox AI**（额度口径不透明）、**Replit / Devin**（高客单云环境/ACU）。

| 平台 | 6 维初评 | 主体与 ZDR 合规 | 各档价格与额度机制 | 核心模型与兼容 | 优缺点与避坑提示 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[Zed Pro](https://zed.dev/pricing)** | **67 / 3.4★**<br/>*(C+ 级·v1.1)* | `Zed Industries, Inc.`（美国·开源编辑器；[托管 ZDR 有安全例外](https://zed.dev/docs/ai/privacy-and-security)） | Personal `$0`（无限 BYOK；Pro 试用仅限 GPT-6 Luna，14 天或 `$5` 先到为止）；**Pro `$10/月`**（`$5` 托管额 + 无限预测，托管按 **API 原价 `+10%`** 计费）；Biz `$30/席/月`（无固定托管额） | Claude / GPT-6 / Gemini + 任意 BYOK | ✅ 极度透明无暗倍率；❌ 仅含 `$5`（`0.5×`）托管额，无高倍池（`12/24` v1.1 复评 `73→67`） |
| **[Augment Code](https://www.augmentcode.com/pricing)** | **66 / 3.3★**<br/>*(C+ 级·团队神价)* | `Augment, Inc.`（Harness 旗下·美国；**SOC 2 Type II + ISO 42001 + 明文禁 AI 训练**） | **Standard `$20/月`** / **Business `$100/月`**（**不按人头收费，最多含 50 席位共享池！**）；超额 PAYG | Claude + 自研大型代码库 Context Engine；VS Code/JetBrains/CLI | ✅ 5–50 人团队免席位费+满分零训练；❌ 个人仅 `1×` 额度，LLM 推理**另收 40% 固定服务费**（`12/24` v1.1 复评 `72→66`） |
| **[Qoder Intl](https://docs.qoder.com/account/pricing)** | **79 / 4.0★**<br/>*(B+ 级)* | `Bright Zenith Pte. Ltd.`（新加坡·阿里系；完整 ZDR `🔍 待核`） | Free `$0`（14 天试用 300 Credits+BYOK）；Lite `$10`（首 `$4.9`，1K）/ Pro `$20`（首 `$9.9`，2K）/ Pro+ `$60`（6K）/ Ultra `$200`（20K） | Qwen / DS / GLM / Kimi / MiniMax；IDE/CLI/JetBrains | ✅ 付费档**每日可手领 `100 Credits`** + 新模型免费池加分；❌ `12/13` M4 免费池已结束（期后是否仍 `0.16×` `🔍 待核`） |
| **[Abacus.AI](https://abacus.ai/pricing)** | **76 / 3.8★**<br/>*(B 级)* | `Abacus.AI`（美国旧金山；个人版严格 ZDR 原文 `🔍 待核`） | Basic `$10/月`（首月 `$7`，20K Credits，限 3 次 Agent）；**Pro `$20/月`**（30K Credits，不限次 Agent & CLI） | 100+ 旗舰（Opus/Sonnet 5.5、GPT-6.3 Astra、Gemini 4）+ 图像视频 + **CodeLLM IDE** | ✅ 全能低价平替；❌ Credits 扣减黑箱、无对外通用 OpenAI API |
| **[Warp](https://www.warp.dev/pricing)** | **69 / 3.5★**<br/>*(C+ 级)* | `Warp Dev, Inc.`（美国；**全档含 Provider ZDR + SOC 2 Type II**） | **Free `$0`**（2026 个人 **BYOK + 自定义端点**）；Build `$20`（年 `$18`）/ Biz `$50`（含 `$20`/席）/ Max `$200`（年 `$180`） | 官方模型 + 自定义端点直连 OpenRouter/LiteLLM/Z.ai；macOS/Linux 终端 | ✅ Free 档白嫖 AI 终端且全档 ZDR；❌ 按美元 API 费率计量无高倍池、Add-on 规则年内变动两次 |
| **[Mistral Vibe](https://mistral.ai/pricing/)** | **67 / 3.4★**<br/>*(C+ 级)* | `Mistral AI`（法国巴黎·GDPR + DPA + Trust Center） | Free `$0`；**Pro `$14.99/月`** / **Max `$74.99/月`**（**`5× Pro` 用量 + 高峰优先/更快响应**）/ **Team `$24.99/人·月`**（均不含税，Fair Usage） | Web/CLI/IDE Agent；[Mistral 5 Flash / Nano 预览](https://mistral.ai/news/mistral-5/)对所有付费 Vibe 用户开放，未公告专属 API 调用额度 | ✅ 欧洲大厂合规强、低于 `$20` 入门+新增 Max 重度档；❌ 仅限 Mistral 模型、无高倍池 |
| **[T3 Chat](https://t3.chat)** | **65 / 3.3★**<br/>*(C+ 级·纯Web)* | `Ping Labs`（美国；官网原表与 ZDR `🔍 待核`） | Free `$0`；**Pro `$8/月`**（每 4h 自动补额 + 月限）；Premier `$50/月`（10× 额度） | 多厂前沿对话模型 + 搜索 + 生图（纯高速 Web 客户端） | ✅ `$8` 全网最低多模型门槛；❌ 无 API / CLI / IDE 接入（生态扣分） |
| **[Factory Droid](https://factory.com/pricing)** | **62 / 3.1★**<br/>*(C 级)* | `Factory AI, Inc.`（美国；**ZDR/SSO/审计日志仅限 Business+**） | Pro `$20` / Plus `$100`（5×）/ Max `$200`（10×）/ Teams `$60+$40/人` | 多模型自主工程 Agent（CLI / Web / IDE） | ✅ 全链路工程 Agent；❌ 定价页未披露精确 Token 池与杠杆倍数 |
| **[TRAE Intl](https://www.trae.ai/pricing)** | **58 / 2.9★**<br/>*(⚠️ 避坑)* | `SPRING (SG) PTE. LTD.`（字节新加坡；**`2026-05` 隐私含训练条款，无企业 ZDR**） | Free `$0`（一次性体验+5K 补全）；**Pro `$20/月`**（年付省 17%，含 `$20` 用量）/ Pro+ `$60` / Ultra `$200` | Auto + 全模型列表；TRAE 独立 IDE + 10–20 并发云任务 | ⚠️ **Pro 从 `$10` 涨至 `$20`（沦为 `1×` 额度）**且含训练条款，涉密代码慎用 |
| **[Flowith](https://flowith.io/pricing/)** | **61 / 3.1★**<br/>*(C 级·警示)* | 运营主体与 ZDR 原文 `🔍 待核` | 入门 `$9` / Pro `$19`（正式 `$25`，20K+5K 编码）/ Ultimate `$44`（正式 `$60`）/ Infinite `$200–$500` | 标称 Claude Code / Codex 折扣 + 多模态视频 | ⚠️ **中英文折扣口径冲突（`-70%` vs `6 折`）且按视频非会员价注水**，切勿盲目年付 |
| **[Google Antigravity](https://antigravity.google/pricing)** | **71 / 3.6★**<br/>*(B- 级)* | `Google LLC`（美国·官方隐私遵循 Google AI 条款） | **Individual Free `$0`**（无限 Tab+Command，每周 Agent 额）；**AI Pro `$19.99/月`**（年 `$199.99`）/ Ultra 5x `$99.99` / Ultra 20x `$199.99`（5h 刷新+周限） | Gemini 4 Neon/Carbon/Hydrogen + Claude Sonnet/Opus 5.5 | ✅ Free 档无限补全+高配旗舰体验；❌ [网页云端任务](https://antigravity.google/docs/getting-started/)要求个人 Google AI Pro / Ultra；连接本地 App / CLI 不等同于开通云端任务，无公开 token 杠杆表与外部通用 API |
| **[Poe Subscription](https://poe.com/api)** | **68 / 3.4★**<br/>*(C+ 级)* | `Quora, Inc.`（美国实体；完整企业 ZDR 细则 `🔍 待核`） | Starter `$49.99/年`（10K pts/日）/ **Premium `$19.99/月`**（660K pts）/ Plus `$49.99` / Pro `$99.99` / Max `$249.99`；加量 `$30/1M`（1年） | OpenAI/Anthropic 兼容 API + Web 共享积分池 | ✅ Web 与外部 CLI（Claude Code/Cline）共享订阅池；❌ 按近似 `1×` 消耗，无高倍编码杠杆 |
| **[NVIDIA NIM](https://build.nvidia.com)** | **71 / 3.6★**<br/>*(B- 级)* | `NVIDIA Corp.`（美国芯片原厂；开发试用条款限非生产原型） | **Developer Program `$0`**（`nvapi-` Key，社区实测约 `40 RPM`） | DeepSeek / Llama / Qwen / Mistral 等开源旗舰（OpenAI 兼容） | ✅ 零付费直连开源代码/推理接口；❌ 仅限非生产原型开发，不含 Claude/GPT |
| **[Puter.js](https://developer.puter.com)** | **60 / 3.0★**<br/>*(C 级)* | `Puter Technologies Inc.`（海外开源前端云） | **`$0`（开发者零账单）**（User-Pays 模式由终端用户承担推理） | JS/Node SDK 接入 70+ 厂商 / 400+ 模型 | ✅ 开发者免 API Key 账单；❌ 无独立 CLI API Key，偏 Web 应用集成 |
| **[Bolt.new](https://bolt.new/pricing)** | **60 / 3.0★**<br/>*(C 级)* | `StackBlitz, Inc.`（美国实体） | **Free `$0`**（`1M tokens/月`·`300K/日`）；**Pro `$25/月`**（`10M/月`）；Teams `$30/人·月` | 浏览器 WebContainers 全栈建站（Claude/前沿编码模型） | ✅ 免费 `1M/月` 快速原型；❌ 仅限浏览器全栈，无本地 CLI API |
| **[v0 by Vercel](https://v0.dev/pricing)** | **60 / 3.0★**<br/>*(C 级)* | `Vercel Inc.`（美国云大厂；Business 含训练排除） | **Free `$0`**（7 msgs/日）；**Plus `$30/人·月`**（`$30` `1×` 池 + 每日 `$2` 登录额）；Business `$100/人·月` | 垂直前端 UI / Next.js 全栈生成 | ✅ 每日登录赠额+Biz 默认不训练；❌ 垂直场景限流，非通用编码池 |
| **[OpenScale Unlimited](https://openscale.so/unlimited)** | **75 / 3.8★**<br/>*(B 级)* | `AFG Ventura Teknologi Pte Ltd`（新加坡·YC S22 `Gery Nugraha`；[数据留存页](https://openscale.so/docs/data-retention)：默认 30 天加密不训练，**可选 Private + ZDR 零存储**） | **Lite `$29/月`**（首周 `$6`，官网实查已非旧传 `$39`）/ Plus `$59` / Pro `$119` / Crew `$239`；无限 Token，并发 `2 / 4 / 8 / 16` Agent | 仅 **`DeepSeek V4.1 Flash Standard`**（OpenAI 兼容接口）；[12/25 Fast 升 1214](https://openscale.so/changelog) 后仍需独立按量 Key | ✅ 无 5h/周上限；ZDR 非默认，须主动启用并关闭存储例外；❌ 仅单模型，Lite 限 `2` 并发 Agent（超额插槽降级排队） |
| **[Perch AI](https://perchai.app/pricing)** | **75 / 3.8★**<br/>*(B 级)* | 运营主体未披露；Pro/Ultra/BYOK 不训练（Starter 默认开启训练可关）；**Ultra `Claude Fable 5.2` 保留 30 天并含人工审查** | Free `$0`（`20K PT`）；**Pro `$10/月`**（原 `$20`，`Roost` 最高 `$150` / 手动 `$75`）/ Ultra `$30/月`（最高 `$450` / 手动 `$225`）；另售 **[`Unlimited DeepSeek Pass`](https://www.perchai.app/docs/plans/unlimited-deepseek)**（**常规价 `$14.99/3天 · $29.99/7天 · $99.99/30天`**，`11/30` 前首发 `$69.99` 已止；`10M tok/min`+`60 RPM` 软限速、支持支付宝/微信/稳定币、无 API） | Starter 限 3 款开源（`DS V4.1 Flash 1214` 免费无限活动已过 `12/22 12:59`，Pro/Ultra `2×` 至 `12/31`）；**[12/21 公告](https://www.perchai.app/announcements)：Pro/Ultra 首日上线 `Claude Opus 5.6` & `Sonnet 5.6`**（`1M` ctx、`Opus 5.6` 留 30 天+人工审查）；Pro 含 `GPT-6.2 Sol` / `Claude 5.5` / `Gemini 4` 等 32+；Ultra 加 `Astra` / `Neon` / `Fable 5.2` | ✅ Pro 首推 `$10` 含高达 `15×` 弹性与全旗舰；❌ 无外部公开 API（仅 Perch Web/Desktop/CLI），主体未披露 |
| **[CoralBricks](https://www.coralbricks.ai/subscriptions)**<br/><sub>[Trust](https://www.coralbricks.ai/trust) · [Privacy](https://www.coralbricks.ai/privacy) · [Models](https://www.coralbricks.ai/models)</sub> | **75 / 3.8★**<br/>*(B 级·12/30 复评)* | **`Coral Bricks AI Inc.`**（**SOC 2 Type II 观测期**；**无条件不训练**；控制台可开 **Org 级 ZDR** `No content + no metadata`，`09/04` 生产验证；默认留存 30d 正文/45d 元数据；GDPR/UK GDPR+DPA/SCCs、CCPA、72h 泄露通知） | **`$9.99/月`** 无限 Token（学生大使推 5 人降至 **`$8.99/月`**，好友送 `$10`）；另有圣诞 PAYG 充值翻倍活动至 **`2027-01-10`**（精确 `$9.99→$19.98` / `$24.99→$49.98`，各限 1 次） | **`8` 款开源（订阅内）**：`DS V4.1 Flash`（含 `1214`）+ `Abliterated`、`Amazon Ergo 1.0`、`Qwen4 35B A3B` + `Abliterated`、`Qwen3-TTS`、`Qwen3-ASR 1.7B`、`Cohere Transcribe 2.0` + `Clef 2`（`/v1/systemone`）；**`GLM 5.4` / `Abliterated` 仅在 PAYG/Flex**；**三协议兼容**（OpenAI Chat + Responses 异步 + Anthropic）+ CORS 直连 + 30m 零写入费缓存 | ✅ 实体明确+生产验证 Org ZDR+三协议+无条件不训练+`8` 开源+`DS 1214`；❌ **严格限 `1` 并发（`v1.1` 杠杆封顶 `26`）**、`GLM 5.4` 不在包月内、SOC 2 尚在观测期 |
| **[DeepRelay.ai](https://deeprelay.ai/pricing)** | **62 / 3.1★**<br/>*(C 级·v1.1 复评)* | 特拉华州 `Deeprelay, Inc.`（未披露自然人创始人；[隐私页](https://deeprelay.ai/privacy)宣称内存 ZDR，Batch 30d/风控日志 90d 例外） | Base **`$0.99/月`**（`500M` 输 / `50M` 出，周 `125M/12.5M`）/ Plus **`$4.99/月`**（`2.5B` 输 / `250M` 出，周 `625M/62.5M`）；超额按量 | 订阅池仅 5 款：`DS V4.1 Flash 1×`、`GLM 5.3 Flash 1.75×`、`GLM 5.3/5.4 12×`、`Kimi K3.1 Pro 30×` | ✅ `$0.99` 极低门槛试水；❌ **缓存输入 100% 按模型倍率计入额度**、`12×–30×` 扣量剧烈（`12/24` 按 v1.1 细则从 `68` 降至 **`62`**） |
| **[Cindy](https://cindy.app)** | **66 / 3.3★**<br/>*(C+ 级)* | `上海心动公司`（XD Inc. 港股 `02400`，`Apache-2.0` 开源；官方网关含自动风控与 `180` 天元数据日志） | Free `$0`（纯本地 BYOK）；海外 Plus `$16/月`（送 `$20`）/ Super `$80` / Ultra `$160`；国区 **`¥80/月`**（单月 `¥100`）/ `¥400` / `¥800` | 国区网关共 `44` 款（DS/Kimi/GLM/Qwen/MiniMax/Step/MiMo）；桌面端可 BYOK | ✅ 大厂上市主体稳+原生集成微信/飞书/钉钉；❌ **托管为 `1:1` 额度（仅 8 折月付折扣，结转 ≤50%）**，无编码杠杆 |
| **[TokenRouter.io](https://www.tokenrouter.io/pricing)** | **58 / 2.9★**<br/>*(⚠️ 避坑·纯网关)* | `TokenRouter.io`（**默认零留存**，仅留元数据；可选开 7/30/90 天加密捕获） | Free `$0`（1K 请求）/ **Starter `$29/月`**（100 万请求）/ Team `$99`（1,000 万请求） | 支持 13 家主流上游（BYOK 零加价路由 + 硬预算熔断 + 自动故障切换） | ✅ 合规团队多模型路由与预算管控强；❌ **不含任何 LLM Token（用户仍需 100% 自付上游 API）**，个人编码无杠杆（`12/24` v1.1 复评 `61→58`） |
| **[UplinkSwitch](https://uplinkswitch.ai/#pricing)** | **64 / 3.2★**<br/>*(C 级·v1.1)* | `UplinkSwitch`（默认 ZDR 不存提示/响应；Opt-in Replay / 24h 缓存 / 30d 媒体除外；另含 iPhone App Store 月度订阅） | **Plus `$10→$20`** / **Pro `$25→$50`** / **Max `$100→$200`** / **Ultra `$250→$500`**（[直达购买 `/console/billing?buy=plus`](https://uplinkswitch.ai/console/billing?buy=plus)）；按量 `$3` 起；月度余量不结转 | **`575` 款聊天模型** / 39 厂商（OpenAI / Anthropic / Gemini 兼容；`12/24` 遥测 `Claude Degraded 94.2%`） | ✅ `2×` 月包+`575` 模型+默认 ZDR；⚠️ **中文 `/zh` 隐藏 `Monthly plans` 折叠入口且 `/zh/prepaid-llm-api` 矛盾称「没有订阅」**、银行卡默认勾自动充值（`12/24` v1.1 复评 `66→64`） |
| **[Standard Compute](https://standardcompute.com/pricing)** | **73 / 3.7★**<br/>*(B 级·EU 合规网关)* | `Standard Compute AS`（挪威奥斯陆 Org `938 498 806`；[隐私/ZDR页](https://standardcompute.com/data-privacy)：内存 ZDR 不存正文不训练、EU GDPR、可选 EU/US 推理规则） | Starter **`$19/月`**（首月 `$30`·1 并发）/ Economy **`$39/月`** / Standard `$89` / Pro `$249`（`$0.25` 免卡试用；7 天首购按未用退款；Enterprise 平台 `$0`；另设 `standardcompute.cyou` 并存域名） | 覆盖 Claude 5.2 / GPT-6 / Gemini 4 / DS V4.1 Flash (`1017`) / GLM 5.3 / Kimi K3.1 Pro 等（可 pin 模型或智能路由） | ✅ 挪威实体+EU 合规+ZDR 强、无 5h/周暗限；❌ **本质为 `1×` 算力预算**，靠智能路由切开源省钱（锁定旗舰无高倍池） |
| **[Canopy Wave](https://canopywave.com/pricing)** | **68 / 3.4★**<br/>*(C+ 级·无限降速)* | `Canopy Wave`（与 SAIHEAT 推进合并；**双 SOC 2 Type I & II + 冰岛/加拿大推理 + ZDR**） | **Unlimited* 50M `$15.99/月`** / 200M `$59.99` / 500M `$159.99`（超高速额后无限低速）；**Coding Plan Pro `$30/月`** | Unlimited 仅 **`Kimi K2.6` & `MiniMax M3`**；Coding Plan 含 `GLM-5.2 / Kimi K2.6 / MiniMax M3`（OpenAI 兼容） | ✅ `$15.99` 不断流无限低速+双 SOC 2 ZDR；❌ **包月池锁死旧代 2–3 款模型**（未含自家 `1214` / `K3.1 Pro` / `GLM-5.3`），降速并发未量化 |
| **[DevPass (LLM Gateway)](https://devpass.llmgateway.io/pricing)** | **71 / 3.6★**<br/>*(B- 级·`2×`结转)* | `Polar Lights LLC`（美国特拉华；默认仅存元数据，Responses API 留 30d/滥用标记 90d；可选 `eu.llmgateway.io` EU 端点 + `No AI training`） | **Lite `$29/月`**（`$58`，日 `8%`/周旗舰 `10%`）/ **Pro `$79`**（`$158`，日 `9%`/周 `12%`）/ **Max `$179`**（`$358`，日 `10%`/周 `15%`）；**未使用额度最多结转 50%**；14 天 `<10%` 自助退款 | `140+` 编码模型（Claude / GPT / Gemini / GLM / Qwen / Kimi 等）；OpenAI & Anthropic 兼容（Claude Code / Codex / OpenCode / Cline 等） | ✅ `2×` 真实刊例杠杆+50% 结转+14 天自助退款；❌ **限白名单编码工具**（禁自有应用/非编码）、旗舰周上限 `10–15%`（`10/15` 曾从 `3×` 缩水至 `2×`） |
| **[CheapestInference](https://cheapestinference.com/pools)** | **80 / 4.0★**<br/>*(A- 级·时段无限+ZDR)* | `Cheapestinference Lab, Co.`（美国旧金山；自有开源 GPU 集群，**内存 ZDR 不落盘、不训练**，**SOC 2 Type II + ISO 27001 + GDPR**） | **按每日固定 8h 时段包月无限 Token**（年付 85 折，**锁价只降不涨**）：Core **`$22–$26/月`**（年 `$18.70` 起）/ Frontier `$71–$80` / Flagship `$199–$220` | Core：`DS V4.1 Flash + MiMo V2.6 Flash`；Frontier：`GLM 5.3 + MiniMax M3`；Flagship：`Kimi K3.1 Pro + Qwen3.8 Max`（OpenAI + Anthropic 双协议） | ✅ 锁价不涨+官网降价自动跟降+满分自建 ZDR；❌ **仅限所选 8h 时段**（3 块全买才 24/7）且单 Key 限 `1` 并发 |
| **[Plugsky](https://plugsky.com/flat-rate-ai-api)** | **65 / 3.3★**<br/>*(C+ 级·v1.1)* | `Plugsky Inc.`（美国特拉华；[隐私页](https://plugsky.com/legal/privacy)：GDPR+禁训练，不卖数据；Free 故障切换路由除外） | Hobby `$8/月` / Starter `$20` / **Builder `$60/月`** / **Scale `$120/月`**（首月 7 折/年付 8 折）；⚠️ **`/pricing`（24/48 并发·1,500/5,000 RPM）与 `/flat-rate-ai-api`（10/16 并发·600/1,200 RPM）矛盾** | **实际引擎仅 `Nemotron Ultra 550B / Lightning 30B / MiniMax 428B / Mistral Large 1T`**（OpenAI 兼容，别名含 Legacy alias） | ✅ Builder/Scale 无月度 Token 上限+7 天退款；❌ **官网并发数据自相矛盾**（`12/24` v1.1 复评 `68→65`），且无 DS V4.1/GLM/Claude/GPT |
| **[OMP Pass](https://pass.omp.sh/)** | **71 / 3.6★**<br/>*(B- 级·`6×–10×`多旗舰)* | `Stencil Labs, Inc.`（美国特拉华，**[12/17 已被 `fal` 收购](https://dealroom.co/news/183124-fal-buys-stencil-labs-to-put-coding-agents-under-its-ai-video-tools/)，`omp` CLI 保持独立**；Stripe 收款；DeepSeek 自建宣称 ZDR，但[隐私 §3](https://stencil.so/legal/privacy)/[条款 §3.5](https://stencil.so/legal/terms) **默认允许用代码/输入训练模型，需手动 Opt-out**；含强制仲裁） | 3 个月付折 Core **`$9.89/月`**（`$29.67/3月`，含 `$60`）/ Pro **`$49.89/月`**（`$149.67/3月`，含 `$350`）/ Max **`$98.99/月`**（`$296.97/3月`，含 `$1,000` + `/fast` `/ultrafast`）；单月原价 `$14.99 / $64.99 / $124.99` | **`Gemini 4 Neon` + `DeepSeek V4.1 Flash`（`v19.8.1` 默认·自建 `1M` ctx、`400+ tok/s`）+ `Opus 5.5` + `Astra 6.3`** + `Spotlight`（省 41% 工具 token）+ `Jev` + `Web Search`；**仅限 `omp` CLI（无外部 API）** | ✅ `6×–10.1×` 杠杆+四大旗舰全覆盖+Spotlight 减耗；❌ **无通用外部 API**（锁死 `omp` CLI）、**默认开启训练**、未列 5h/周具体限流窗 |
| **[Vercel Token Pass](https://vercel.com/docs/ai-gateway/token-pass)** | **85 / 4.3★**<br/>*(A 级·`$5` 最高 `20×`)* | `Vercel Inc.`（**实际由 Pass 承接的请求默认 ZDR、不训练**，不等同 [Audited ZDR Strict](https://vercel.com/docs/ai-gateway/security-and-compliance/audited-zdr)） | **`$5 / $20` 每队每月，Hobby/Pro 可单买**；`GLM 5.4 $75 / $150`、`GLM 5.3 $100 / $200`、`DS Flash $50 / $100`（错峰标价单用等值）。各模型共用，同池不叠加；基础档 `20%/5h`，Plus 无短窗。[完整矩阵与扣费边界](./deals-and-risks.md#vercel-token-pass-budget) | `9` 个入选模型 ID（含别名），当前单上游 `Wafer`；[Kimi K3.2 Flash](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway) 仅 Gateway 按量，不在 Pass | ✅ Scoped Key 硬封顶 `429/403`；⚠️ 普通凭证可能回退扣 Gateway 余额，ZDR 需另核实际路由 |
| **[Fireworks Nexus](https://docs.fireworks.ai/nexus/plans)**<br/><sub>[产品页](https://fireworks.ai/product/nexus) · [控制台](https://nexus.fireworks.ai)</sub> | **66 / 3.3★**<br/>*(C+ 级·ZDR 智能路由)* | `Fireworks AI`（美国推理大厂；**全档 `Zero Data Retention` (ZDR)**；账号与 `app.fireworks.ai` 独立） | **Pro `$8/月`**（1 席，滚动窗+月池，无公开美元原表）/ **Team `$10/席·月`**（≤200 席，单席更高）/ Enterprise（按量+SSO/SCIM） | 仅 **`Nexus Auto`** 智能路由（简单轮次走 Fireworks 开源，复杂轮次透传用户自带 Claude/ChatGPT）；直选开源模型限 Enterprise；兼容 Claude Code / Codex / OpenCode / Cursor / VS Code / Copilot / Pi | ✅ `$8` 大厂背书+全档 ZDR+多工具兼容；❌ **`Pro/Team` 不可直选开源模型**、无公开精确月度美元池、旗舰须用户自备 |
| **[Alibaba Cloud Intl Token Plan](https://www.alibabacloud.com/help/en/model-studio/token-plan-personal-overview)** | **78 / 3.9★**<br/>*(B+ 级·新加坡企业云)* | `Alibaba Cloud`（新加坡区；国际企业云条款；与国内人民币版分轨） | **Lite `$6/月`**（新客 `$3`）/ **`20K Cr`** · **Essential `$10`**（`$5`）/ **`45K Cr`** · **Standard `$18`** / **`80K Cr`** · **Pro `$43`** / **`200K Cr`**（新客至 `2027-01-01 00:00 UTC+8`）；加量包 `$15 / 20K / 月` | 统一 Credits 覆盖文本 / 推理 / 视觉 / 语音 / 视频 + 内置搜索/抓取/代码解释器；并发 `1-2 / 2-3 / 3-4 / 6-8`；兼容 Claude Code / Grok Build / Qwen Code / Qoder / OpenClaw | ✅ 大厂新加坡云、`$6` 起全模态+用尽自动暂停；❌ 仅限新加坡区、无 Claude/GPT 闭源旗舰、动态折算未在总览卡直列 |
| **[GreenPT Coding (`Pro Max`)](https://greenpt.com/coding)**<br/><sub>[定价](https://greenpt.com/pricing) · [公告](https://greenpt.com/blog/greenpt-coding-plans-and-greenpt-code)</sub> | **68 / 3.4★**<br/>*(C+ 级·EU 主权 AI)* | `GreenPT`（欧洲托管 / GDPR / ISO 27001 / 不训练；[隐私页](https://docs.greenpt.ai/privacy/privacy-policy)提及 ZDR） | **Pro Max `€60/月`**（`2.3 kWh/周` 共享能源预算，**无免费试用**；`12/24` 实查 `/coding` 与 `/pricing` 已统一 `€60`）；标称 **`~3.5×`** 等效 API 用量 | Plan Key 覆盖 `glm-5.3-flash`、`deepseek-v4.1-flash-1214`（及 `1017`/`-honey`）；`glm-5.3`/`kimi-k3.1-pro` 限按量；OpenAI 兼容 + 内置 OpenCode + Mac/Win **GreenPT Code** App | ✅ 欧洲主权绿电+合规强+OpenCode 开箱即用；❌ `€60` 无试用门槛高、`kWh` 折算不直观、Plan Key 无旗舰闭源模型 |
| **[Oathbreaker AI](https://oathbreaker.ai/pricing)**<br/><sub>[公告](https://huggingface.co/blog/Oathbreaker-AI/uncensored-coding-plan)</sub> | **62 / 3.1★**<br/>*(C 级·去审查会员)* | 独立去审查模型方（无公开 SOC 2 / 大厂法人） | **Builder `$20/月`**（`$20`=`$26.67` 标准价，`1.33×`）· **Operator `$100`**（`$110`=`$146.67`，`1.47×`）· **Architect `$200`**（`$220`=`$293.33`，`1.47×`）；全模型会员 **`7.5 折`**；按量充值永不过期；新户 `$0.10` 试用 | `7` 款去审查开源模型（含 `DS V4.1 Flash 1214`、`GLM-5.4`、`GLM-5.3`、`Kimi K3.1`）；**永久每日约 `$1` 免费去审查 `DS V4.1 Flash 1214`**（PT 午夜重置，有全局共享日上限兜底） | ✅ 去审查开源清晰定价+会员 7.5 折+每日免费 `1214`；❌ 仅 `7` 款模型、独立运营商无 SOC 2 |
| **[RouterPlus DeepSeek Pass](https://routerplus.com/deepseek-pass/)**<br/><sub>[条款](https://app.routerplus.com/pass/terms) · [对比 Vercel](https://routerplus.com/deepseek-pass/vs-vercel-token-pass/)</sub> | **79 / 4.0★**<br/>*(B+ 级·无5h/周窗单模)* | `EVO HQ Inc`（美国特拉华·**YC 投资**；默认 **ZDR** 端点不存正文；条款 `2026-12-26`；无 SOC 2 报告链接） | **Pass `$5/月`**（`$125` / `5` 并发 / `60 RPM` / `6M TPM`）· **Plus `$10/月`**（`$260` / `10` / `120` / `12M`）· **Max `$50/月`**（`$1,500` / `20` / `300` / `30M`）— **`01/02 11:00 CST` 实测：凌晨 `$5` 短暂开购后，全三档再次转为暂停新购/候补（存量续费正常）**；**无 5h/周窗**（首购/升级 24h 限 `20%`）；缓存按 `$0.006/M` 计（非 `1:1`）；超额默认开 PAYG 扣预付余额（`$0.04/$0.0008/$0.16`，不自动扣卡） | 仅 **`1` 款模型：`DeepSeek V4.1 Flash 1214`**（原生精度）；OpenAI 兼容 API（Claude Code / OpenCode / Cline / OpenAI SDK，全组织 Key 通用，限 1 组织/1 卡） | ✅ `$5` 享 `25×–30×` DS 峰值额（折自家超低 PAYG 仍 `3.33×–4.0×`）+ 无 5h/周窗 + 真实缓存价 + YC/ZDR；❌ **全三档再次暂停/候补（无 ETA）**、**仅单模型**、新上线无长期口碑/SLA、对比页误把 Vercel `$100`（GLM）标作 DS 额度 |
| **[Regolo.AI (`Core / Boost`)](https://regolo.ai/pricing/)**<br/><sub>[GLM-5.3 算账](https://regolo.ai/compare/glm-5-3-pricing-breakdown/) · *待直连复核*</sub> | **73 / 3.7★**<br/>*(B 级·EU 固定 Token)* | **`Seeweb`**（意大利老牌云厂商，米兰/弗罗西诺内自有绿电机房；架构级 **ZDR** 不落盘、**GDPR / EU AI Act**、规避 US CLOUD Act） | **Core `€39/月`**（`600M tokens/月` · **日上限 `20M`**；摘要见前 3 月 3 折 `€11.70/月`）· **Boost `€89/月`**（`1.5B tokens/月` · **日上限 `50M`**） | OpenAI 兼容 API（LLM / 视觉 / OCR / Embedding）；含 `GLM-5.3/5.2`、`Qwen3.8-27B`、`Gemma 4` 等开源权重（无 Claude/GPT 闭源旗舰；未确认 `1214`） | ✅ 老牌意大利云 `Seeweb` + 架构级 ZDR + `~€0.065/M` 直观 Token 包；❌ **本机 `ego-browser` 直连报 `ERR_CONNECTION_CLOSED`**（缓存倍率/并发/超额规则待直连复核）、设日切帽 |
| **[Phoenix Grove (`PGSGrove`)](https://api.pgsgrove.com/plan/)**<br/><sub>[倍率表](https://api.pgsgrove.com/docs/usage-rates) · [隐私 v2.3](https://home.pgsgrove.com/privacy-policy) · [状态页](https://status.pgsgrove.com/)</sub> | **81 / 4.1★**<br/>*(A- 级·结转银行+保底)* | `Phoenix Grove Systems LLC`（美国马萨诸塞州；美国托管不卖数据不训练、无广告追踪；*PGS AI 存对话记忆且特定情形允许人工审查，非全站 ZDR*） | **Taster `$3.99/月`**（`670M` Flash，无银行/保底）· **Basic `$12.95`**（`2.7B` Flash / `14M/天` 保底 / `85M+` Adv / `6` 并发）· **Pro `$24.95`**（`5.2B` / `27M/天` / `165M+` / `10` 并发）· **Elite `$50`** / **Ultra `$99`** / **Canopy `$195`**（`10B–42B`）；`5h` `1/8`、`周` `1/2`；**`Basic+` 享最多 `10` 天 Rollover Bank**（取消即失效） | **`31` 款开源全不锁档**（含 `DS V4.1 Flash 1214` `0.16×`、`GLM-5.4`/`5.3`、`MiMo V2.6 Pro` `1.00×`、`Hy4`、`Qwen4 35B A3B`）；OpenAI 兼容 API（最多 `5` Key）+ PGS AI App | ✅ 规则极透明（公开相对抽额表与状态页）+ 10 天结转银行 + 每日 Flash 保底 + 高并发；❌ Flash 数字基于半价促销（无截止日，恢复后约减半）、无闭源旗舰、非全站 ZDR |
| **[Malibu Unlimited](https://malibu.tech/unlimited/)**<br/><sub>[Member Tiers](https://malibu.tech/plans/) · [隐私](https://malibu.tech/privacy/) · [条款](https://malibu.tech/terms/)</sub> | **73 / 3.7★**<br/>*(B 级·单模无限/pre-1.0)* | 新加坡运营（`team@malibu.tech`，**未披露具体法人注册实体**；自标 **`pre-1.0`**；含社区 Apple Silicon 节点与 `$MALIBU` 路线图；**标准路由非 TEE**，`-tee` 硬件隔离须另走 PAYG） | **`$29/月/席`**（年付 `$290`、**`$1` 1 天试用**仅卡；最多叠 `5` 席 `$145/月`）；支持卡/支付宝/微信/Base USDC/Tron USDT；**`8M` 加权全速单位/24h**（`1×` 出/推理、`0.25×` 新入、`0.005×` 缓存，折编码约 `~294M/天` ≈ `8.8B/月`），超额降慢车道（`200k–400k/hr`、`429` 可重试）；另附 `250 reqs/d` 免费模型；Member Tiers `$9–$149` 为永不过期 PAYG 储值（5–12% 折扣） | **`$29 Unlimited` 仅 `1` 款：`DeepSeek V4.1 Flash 1214`**；**三协议兼容**（OpenAI + Anthropic + Responses API）；Claude Code / Codex / Cursor / Windsurf / Zed / OpenCode / Cline / Roo Code / Pi / Hermes；同 Key 可按量调用 Claude / GPT / 去审查 / `-tee` | ✅ 无月顶/无 5h 周锁 + 加权规则与慢车道极透明 + 三协议 + 支付宝/微信/Crypto + `$1` 试用；❌ **未披露法人实体、`pre-1.0`、单模型、`-tee` 隔离不在包月内** |
| **[EastRouter](https://www.eastrouter.com/pricing)**<br/><sub>[关于](https://www.eastrouter.com/about)</sub> | **58 / 2.9★**<br/>*(⚠️ 避坑·privacy 404)* | 香港运营（仅列 3 位联创姓名，**未披露注册法人公司名**；**`/privacy` 直接 `404 NOT_FOUND`**；无 ZDR；弹窗明写 **Google 广告标签强制运行** + X/InsiderData360/Smartlook） | **Starter** 首月 `$5`/续 **`$20/月`**（`$100` `5×`/周 `$50`/`3` 并发）· **Pro `$99`**（`$600` `6×`/`6` 并发）· **Max `$200`**（`$1,400` `7×`/`10` 并发）；无 5h 窗，首付 7 天可退；另售 **`$4,999` 终身 `Gold Pass`**（宣称 `$73K` 面值，yr1 `$100/d`→yr2–6 `$20/d`→yr7+ `$5/d`）及永不过期 PAYG（`$10→$20` / `$100→$250`） | 亚洲开源（`GLM`/`Kimi`/`DeepSeek`/`MiniMax`，`Qwen` 需申请）；OpenAI + Anthropic 兼容（Claude Code / Cline / OpenClaw / Hermes） | ✅ `5×–7×` 无 5h 窗+7 天退款；❌ **`/privacy` 404 + 强制广告追踪 + `$4,999` 终身买断高风险 + 竞品表误将 `OpenCode Go` 标为 `$15`（实 `$200`）** |
| **[HIPS](https://hips.com/pricing)**<br/><sub>[Coding](https://hips.com/coding) · [隐私 v1.28](https://hips.com/legal/privacy)</sub> | **68 / 3.4★**<br/>*(C+ 级·开放注册/1.25×)* | `HIPS Payment Group Limited`（爱尔兰 CRO `639131` · EU GDPR / DPC 主管；爱沙尼亚 `OÜ` 处理器）；API/`hi` CLI 不写日志、默认不训练且禁跑 Community GPU 节点；**但**非全模型 ZDR（未标 `"ZDR"` 上游可留存训练）、**Funvibe 默认可训练需关闭**、身份核验含人脸检查 | **PAYG `$0/月`**（`60 RPM / 10` 并发）· **Pro `$20/月`**（含 **`$25`** / 超额文本 `5% off` / `150 RPM / 20` 并发）· **Business `$200/月`**（含 **`$250`** / `10% off` / `600 RPM / 60` 并发 + 按毫秒 Serverless GPU）；**赠额按周发放、当周过期不结转**（独立充值不受影响） | **`33` 款 Chat**（`Claude Opus/Sonnet 5.5`、`Gemini Carbon/Neon`、`DS V4.1 Flash 1214`、`DS V4 Pro`、`GLM-5.3/5.4`、`Kimi K3.1 Pro`、`MiMo V2.6 Pro`）+ `46` 图/音/Embedding；**三协议 + `hi` CLI** 一键启动 `15` 种 Agent | ✅ EU 正规实体+透明分列缓存单价（`DS Flash $0.148/$0.0044/$0.56`）+`hi` CLI 极全；❌ **仅 `1.25×` 杠杆且周过期**、无 SLA、非全模型 ZDR、Funvibe 默认训练 |
| **[Relace Scrips](https://relace.ai/scrips)**<br/><sub>[PAYG 定价](https://relace.ai/pricing) · [ZDR 政策](https://relace.ai/legal/zero-data-retention-policy) · [状态页](https://status.relace.ai/)</sub> | **80 / 4.0★**<br/>*(A- 级·一次性限1张/ZDR)* | `Squack, Inc.`（美国 · 品牌 `Relace`；Stripe 收款，含强制个人仲裁；**独立成文 `Zero Data Retention Policy`** 优先级高于 Privacy Policy，覆盖 Prompt/源码/Output，KV 缓存仅驻留易失内存、不落盘/不训练/不向人员暴露；无公开 SOC 2 链接） | **`$5` / 张（含 `$125` 算力）**，按 DeepSeek 官方峰值刊例计（`$0.30/$0.006/$1.20` per M = **`25×`**；折 Relace 自家 PAYG `$0.10/$0.002/$0.40` 仍 **`8.33×`**）；单张上限 `416M` 入 / `20.8B` 缓存 / `104M` 出（约 `500` 次 `220K` 对话）；**30 天后作废、每组织限 `1` 张、先到先得**；**无 5h/周窗**（`5M TPM`）；滥用封号全额退款 | Scrip **仅限 `1` 款：`DeepSeek V4.1 Flash 1214`**（PAYG 另有 `Kimi K3.1 Pro` `$1.50/$0.15/$7.50` 与 `GLM 5.3` `$0.75/$0.075/$2.40`，不在 Scrip 内）；**OpenAI + Anthropic 双协议**（Claude Code / Codex / OpenCode） | ✅ **`25×` 峰值（折自家 PAYG 仍 `8.33×`）+ 无 5h/周窗 + `5M TPM` + 双协议 + 极完善独立 ZDR + OpenRouter 同款背书**；❌ **一次性限量券（不可续费月卡）、每组织限 `1` 张、仅单模型、未列并发请求上限/SLA** |

<a id="clinepass-archive"></a>

### ClinePass（已停售）

[Cline 公告](https://cline.bot/)与[官方时间表](https://docs.cline.bot/joining-replit#timeline)区分了托管服务和开源客户端：

- **2026-12-16 起**：停止新注册、新购 ClinePass 和购买积分；停止自动续费和自动充值。
- **2027-01-15**：已有订阅和积分停止使用，账户登录、管理面板和桌面端连接器也将停用。官方未注明具体时刻，建议提前处理余额。如需退款，可通过[官方退款申请页](https://app.cline.bot/refund-request)提交申请。
- **继续使用客户端**：VS Code 扩展、JetBrains 插件、CLI 和桌面端仍可使用。原来使用 Cline 账户的任务，需[改用自己的 API Key 或本地模型](https://docs.cline.bot/joining-replit#keep-using-cline)。本地任务、历史记录、设置和已保存的 API Key 不受影响。

**历史记录（非在售报价）**：`Cline Bot Inc.`，原 `$9.99/月`（可能另收手续费），原 **72 / 3.6★**（B-）。[12/16 复核](../changelog.md#2026-12-16-复核)时为 5h 滚动、自然周和自然月；[托管遥测](https://docs.cline.bot/enterprise-solutions/monitoring/telemetry#code-and-prompts)可能含提示与回复，未核实全链路 ZDR。
