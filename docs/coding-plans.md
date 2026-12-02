# 💎 第三方订阅制 Coding Plan 详表（9 家 + 避坑专区）

![Last Reviewed](https://img.shields.io/badge/数据复核-2026--11--30-blue?style=flat-square)
![Scope](https://img.shields.io/badge/分类-高性价比主推%20vs%20避坑警示-orange?style=flat-square)

> **快速跳转**：[↩ 返回首页](../README.md) · [📊 5家全量模型对照](./models-matrix.md) · **高性价比主推**：[OpenDesign](#21-opendesignopen-designai设计-agent--编码混合-5) · [OpenCode Go](#22-opencode-console-goopencodeai最透明的额度矩阵-45) · [OpenKodo](#23-openkodoopenkododev全模型订阅按官方刊例价扣额度) · [CodingPass](#24-codingpasscodingpassaiclaude-旗舰中心) · [CommandCode](#25-commandcodecommandcodeai激进低价--充值结转-35) · [Atlas Cloud](#26-atlas-cloud-coding-planatlascloudai机制最像主打四家的竞品) · [FreeBuff](#27-freebufffreebuffcom广告补贴型按小时计量) · **🆕 [全网增补 4 家](#四海外新兴高性价比-coding--agent-订阅4-家)** · **⚠️ 避坑专区**：[Charm Hyper](#31-charm-hyperhypercharmland-1改版同价缩水-7-倍) · [DeepAI](#32-deepaideepaicom通用全家桶编程非核心) · [黑箱平台预警](#33-黑箱平台预警)

> 本页「订阅制」指按月/年付费换取固定额度池（美元 / credits / 小时），区别于按 token 后付费。评分（\*）为 [AIPlanHub](https://github.com/HsMirage/AIPlanHub) 维护者基于实测与社区反馈给出，非官方数据。

---

## 二、高性价比主推阵营（7 家）

### 2.1 OpenDesign（open-design.ai）—「设计 Agent + 编码混合」⭐ 5★

**复核 2026-12-02** ｜ 计量：每月模型用量额度池，Go 同时受 5 小时 / 7 天窗口限制，不结转；以工作空间订阅，**不限成员数、不收席位费**；仅支持升档 / 月转年，不可降档。官方页档位名义为 Go / **Go Plus** / **Go Pro** / **Go Max**（下文简写 Plus / Pro / Max）。

- **Coding Plan 使用窗口**（[官方计费说明](https://open-design.ai/help/billing/) · [额度与重置规则](https://open-design.ai/model-credits/)）：Go 的常规 **DeepSeek V4.1 Flash 1017** 最高 **$10 / 5h、$30 / 7d**；**Flash Eco** 最高 **$18 / 5h、$55 / 7d**。两者是共享池内按模型折算的用量上限，不是可叠加的赠金；OpenDesign 站内与 API 共用额度和窗口。新订阅的 7 天窗口从订阅时刻起算。Plus / Pro / Max 的 Coding Plan 仅有 7 天窗口，Top Model Credits 不受这两个窗口限制。

| 档位 | 月付 | 首月 | 年付 | 总额度 | 构成 | 并发 |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| **Go** | $10 | $8 | $84（$7/月） | **$220** | 仅 Coding Plan（无旗舰） | 10 |
| **Plus** | $20 | $16 | $168（$14/月） | $310 | Coding $290 + 旗舰 $20 | 20 |
| **Pro（最受欢迎）** | $100 | $80 | $840（$70/月） | $780 | Coding $660 + 旗舰 $120 | 30 |
| **Max** | $200 | $160 | $1,680（$140/月） | $1,410 | Coding $1,110 + 旗舰 $300 | 50 |

**Coding Plan（13 款 / 14 行，Go / Plus / Pro / Max）**：

| 档级 | 代表模型 | 额度（四档） |
| :--- | :--- | :--- |
| 主力 | DeepSeek V4.1 Flash | $120 / $160 / $360 / $600（谷价最高 291,200 次 / 7 天） |
| 次档 | V4 Pro、Kimi K2.7 Code、GLM-5.3 Flash、MiniMax M3.1 Flash、Hy4 Preview、DS V4 Flash、V4 Flash Vision Exp | $60 / $80 / $180 / $300 |
| 小档 | MiMo V2.6 Pro / Flash、新增 Claude Haiku 5.5、新增 GPT-6 Luna | $15 / $20 / $45 / $75 |
| Eco | DeepSeek V4.1 Flash Eco | $220 / $290 / **$660** / **$1,110** |
| 活动 | DS V4.1 Flash Off-peak promo（每周，不叠共享额度） | $60 / $80 / $180 / $300 |

**旗舰 18 款**（「View all 18+」口径）：GPT-6 Astra、Claude Fable 5.2/5.1、Opus 5.5、GPT-6 Sol、GPT-6.1 Terra、Kimi K3.1 Pro、Muse Ember、Muse Spark 1.3、Gemini 4 Neon/Hydrogen/Argon、Kimi K3、Grok 4.7、Gemini 3.8 Flash、Claude Sonnet 5.5、Muse Wonder、Claude Haiku 5.5、GPT-6 Luna、GLM-5.3 Flash-X。

> [!WARNING]
> - 旗舰款数在 **18 / 20 / 24** 之间反复（11.25 标准页 20 款、黑五模板 24 条；11.28 回 18 款），但**价格 / 额度 / 并发三轮完全一致**，按款数做决策不可靠。
> - **年付是首年折扣、次年原价**（Go $84→次年 $120/年、Plus $168→$240、Pro $720→$1,200、Max $1,200→$2,400），与卡面 $840/$1,680 并存属页面矛盾。
> - **黑五截止升级**：官方 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00`，但 `/pricing` 可见层仍未渲染截止文案；12/05 由历史/第三方升为官方 HTML 证据，**可见文案仍待核**，年付首年折扣矛盾不变。
> - 黑五条款：Go/Plus 2 倍用量、Pro/Max 10 倍用量；Claude/GPT 低至 8 折；7 天无限用点名 DS V4.1 Flash Eco / V4.1 Flash / HunYuan 4 Flash（FAQ 限年付 Pro/Max）；新客试用额度仅限 DS-V4.1-Flash。

---

### 2.2 OpenCode Console Go（opencode.ai）—「最透明的额度矩阵」⭐ 4.5★

**复核 2026-11-30** ｜ 计量：每模型双轨「请求数 / 5 小时 + 月度美元上限」；5h = 月 20%、周 = 月 50%；超额可充值 + Extra Usage；限额后仍可用免费模型兜底。客户端支持 OpenCode / Claude Code / Codex / Pi / Hermes。

| 档位 | 月价 | 说明 |
| :--- | ---: | :--- |
| **Go** | $10 | 5h 限额 $12 / 周 $30 / 月 $60 |
| **Go Plus** | $40 | 价格 4 倍；各模型额度 2–4 倍不等（17 行≈4×、6 行≈3×、5 行=2×） |
| **Go Teams** | $20/人（2 席起） | 每成员各享 Go 限额，各模型月额度比 Go 高 $5 |

- **关键额度（Go / Plus）**：DS-V4.1-Flash 43,300 次 / 5h（Plus 86,700）、月额度 **$100/$200**；Kimi K3 $15/$60；Qwen4 Max $15/$60；GLM-5.3 **$200/$400**；MiMo-V2.6-Flash 30,100 次 / 5h；LongCat 2.5（已转付费）5h 11,400/45,700、月 $60/$240。
- **目录**：付费 + 免费兜底模型；⚠️ **PR #3 官方边界**：OpenCode Console 免费模型**仅限 OpenCode 客户端**（其他客户端调用返回 `403`），不可当作通用 API 中转。
- ⚠️ 维护者实测：**有人发现缓存命中被人为干预**，重度依赖 Prompt Caching 的实际成本高于宣传价。
- ⚠️ Gemini 4 Argon 50% off（11/30 口径）在官方 pricing 页未见促销或日期，标**待核**；不要按已确认折扣预算。

---

### 2.3 OpenKodo（openkodo.dev）—「全模型订阅，按官方刊例价扣额度」

**复核 2026-12-02** ｜ 数据源：`api.openkodo.dev/api/public/plans`（官网定价页自身调用的公开接口；接口 `Go updated_at` = **2026-11-30T01:50:42Z**、`Pro updated_at` = **2026-11-30T16:34:16Z**，模型最新 = **2026-12-01T17:09:29Z**）。页面表格为 JS 渲染、HTML 为空，**一切数值以接口为准**。

**计量**：**1 credit = $1 官方刊例价**（无倍率、无 markup），按实际用量扣 micro-dollar；cache 读 / 写分别计价；套餐额度不结转，用完转钱包（1:1、不过期），两者皆空才 `402`。触单模型月上限 → `429 model_monthly_limit`；触 5h 上限 → `429 model_five_hour_limit`。峰时 / 谷时定义接口本轮未返回；此前「工作日 UTC 01:00–04:00、06:00–10:00」仅作历史参考 / 待核，勿据此自动切换。当前仅 `DeepSeek V4 Pro 0813`（0.66/1.98）与 `hy4-flash`（0.18/0.72）保留非零 `offpeak_*` 字段，`V4.1 Flash 1017` 已于 11-30 清零、`Economy` 已下架。

| 套餐 | 月付 | 年付 | 月度池 | 5h 上限 | 周上限 | Key | 并发 | 单模型月上限 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Go** | $9.9 | **$99**（$8.25/月） | $100 | **$25** | $50 | 3 | **20** | $10–100（6 档） |
| **Pro** | $19.9 | **$199**（$16.58/月） | **$250**（11-28 起，原 $200） | **$50** | $100 | 6 | **40**（官网与接口一致） | $20–200（6 档通常 ×2；`hy4` $150/6,000 为 ×2.5） |

- 年付 = **付 10 得 12**（省 16.7%）；邀请码首月 Go **$4.90**（仅月付）；[官方新手指南](https://openkodo.dev/docs/getting-started)写明**新账号不再赠送体验额度**（无长期免费层，API 需订阅 Go/Pro）。Pro 独有 2× 并发、优先路由、6 Key、365 天分析。
- **12-02 重大精简（68 → 37 款，-31）**：聊天 `29 → 19`（下架全部 5 款 Qwen、全部 3 款 Kimi、`deepseek-v4.1-flash-economy` 与 `MiniMax-M3.1-Flash`）；图像 `4 → 0`（全部下架）；嵌入 `2 → 0`（全部下架）；视频 `33 → 18`（下架全部 4 款 Seedance、全部 7 款 HappyHorse、全部 4 款 MiniMax-H3）。`glm-5.3-flashx` 涨价至 **`0.3944 / 1.3803`**（cache 读 `0.1124`）。

**单模型月上限把「杠杆」切成 6 档**（Go；Pro 通常 ×2，`hy4` ×2.5，12-02 取消 `$33 / $22` 档）：

| Go 月上限 | 杠杆 | 覆盖模型 | 数量 |
| ---: | ---: | :--- | ---: |
| $100 | **10.1×** | DeepSeek V4.1 Flash 1017、GLM-5.3 | 2 |
| $66 | 6.7× | MiniMax-M3、GLM-5.2 / -Flash / -FlashX | 4 |
| $60 | 6.1× | 混元 Hy4 | 1 |
| $30 | 3.0× | `hy4-flash` | 1 |
| $17 | **1.7×** | GPT-6.2 Sol、DeepSeek V4 Pro、MiniMax-M2.7 / -highspeed、GPT-5.6/6/6.1 系列等 | 9 |
| $10 | **1.0×** | GPT-6 Astra、GPT-6.2 Astra | 2 |

<details>
<summary><b>📊 展开查看：OpenKodo 请求数折算 & 与 OpenCode Go（$10/月）逐项对标</b></summary>

**折算成请求数**（单次 = 12K 输入 / 99% 缓存 + 600 输出，标准价）：

| 模型 | 单次成本 | $ 上限能跑 | 5h 上限 | 实际取小 | 杠杆 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `deepseek-v4.1-flash-economy` | $0.00033 | 302,195 | 56,400 | **56,400** | 10.1× |
| `deepseek-v4.1-flash-1017` | $0.00041 | 241,756 | 56,400 | **56,400** | 10.1× |
| `glm-5.3-flash` | $0.00067 | 97,865 | 7,700 | **7,700** | 6.7× |
| `hy4-flash` | $0.00150 | 20,000 | 3,500 | **3,500** | 3.0× |
| `glm-5.3` | $0.00590 | 16,958 | 1,450 | **1,450** | 10.1× |
| `MiniMax-M3` | $0.00294 | 22,467 | 3,850 | **3,850** | 6.7× |
| `qwen3.7-plus` | $0.00196 | 33,701 | 5,170 | **5,170** | 6.7× |
| `deepseek-v4-pro-0813` | $0.00153 | 11,122 | 1,210 | **1,210** | 1.7× |
| `qwen3.8-max` | $0.00681 | 2,496 | 198 | **198** | 1.7× |
| `kimi-k3.1-pro` | $0.00862 | 1,973 | 176 | **176** | 1.7× |
| `gpt-6.2-sol` | $0.00743 | 2,289 | 1,200 | **1,200** | 1.7× |
| `gpt-6.2-astra` | $0.02971 | 337 | 700 | **337** | 1.0× |

**与 OpenCode Go（$10/月）对标**（5h 请求 / 月额度）：

| 模型 | OpenKodo Go | OpenCode Go | 5h 倍数 | 月额度倍数 |
| :--- | :--- | :--- | ---: | ---: |
| DeepSeek V4.1 Flash 1017 | 56,400 / $100 | 43,300 / $100 | 1.30× | 1.00× |
| GLM-5.3 | 1,450 / **$100** | 2,640 / **$200** | **0.55×** ❌ | **0.50×** ❌ |
| GLM-5.3-Flash | 7,700 / $66 | 6,320 / $60 | 1.22× | 1.10× |
| Kimi K3 | 121 / $17 | 98 / $15 | 1.23× | 1.13× |
| Kimi K3.1 Pro | 176 / $17 | 147 / $15 | 1.20× | 1.13× |
| Qwen3.8-Max | 198 / $17 | 162 / $15 | 1.22× | 1.13× |
| MiniMax-M3 | 3,850 / $66 | 3,210 / $60 | 1.20× | 1.10× |
| Qwen3.7-Plus | 5,170 / $66 | 4,310 / $60 | 1.20× | 1.10× |
| Hy4（混元） | 2,400 / $60 | 2,710 / $60 | **0.89×** ❌ | 1.00× |

</details>

> [!TIP]
> - ⚠️ **一个 5h 窗口能吃光整月旗舰额度**：GPT-6 Astra（$20.80 对 $10）、GPT-6.2 Astra 等 $10 档按标准价折算即超月上限，第一小时必撞 429；Claude 系旗舰 11/30 已从目录下架。
> - 💡 **谷时口径待核**：DeepSeek 三款 offpeak 为 API 基准 50%，但接口未返回峰谷时段定义；此前「避开北京时间 09:00–12:00、14:00–18:00」仅作历史参考，勿据此自动切换。
> - **结论**：跑 DeepSeek Flash / GLM-5.3-Flash 选 Go 年付 $99；跑 GLM-5.3 / 需要免费兜底 / Grok / Gemini 选 OpenCode Go；跑 GPT Astra / 高价 GPT-6 档两家都不划算。
> - 68 款全量价目见 👉 **[附录：openkodo-models.md](../openkodo-models.md)**。

---

### 2.4 CodingPass（codingpass.ai）—「Claude 旗舰中心」

**复核 2026-11-30** ｜ 计量：所有模型共用一份月度美元额度（按官方 API 价计），叠加 5 小时 / 周限额；不结转、无超额扣费（429 + 重置时间）；用量 ≤5% 可全额退款；年付 = 10 倍月价（送 2 个月）。

| 档位 | 早鸟月付 | 12.26 后 | 旗舰主打 | 旗舰月额度 | 模型数 | 并发 |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| **Go** | $10 | **$20** | Claude Sonnet 5.5 | $60（≈2,050 次） | 14 | 2 |
| **Plus（推荐）** | $30 | **$40** | Claude Opus 5.5 | $200（≈3,420 次） | 23 | 4 |
| **Pro** | $100 | $100 | Claude Fable 5.2 | $500（≈5,090 次） | 27 | 10 |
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
> **早鸟价 2026-12-25 截止**，12.26 起 Go → $20、Plus → $40（+100%）、Studio → $299；早鸟订阅不中断即永久锁定。

---

### 2.5 CommandCode（commandcode.ai）—「激进低价 + 充值结转」⭐ 3.5★

**复核 2026-11-30（v1.93.5，441 个版本）** ｜ 计量：月度美元额度 + 超额充值（**结转永不过期**）；升降级无罚金；额度用尽可手动 / 自动充值，按底层 API 成本零加价。

| 档位 | 月价（+手续费） | 额度 | 请求估算 | 模型范围 |
| :--- | ---: | :--- | ---: | :--- |
| **GO** | $1 | $10（优惠后 ~$15） | ≈9K | 开源 + 精选闭源；**官方含 API access with credits（OpenAI/Anthropic 兼容端点）** |
| **GOAT** | $10 | 最高 $100 | ≈75K | + Ling 3.1 Flash / DS-V4.1-Flash / GLM-5.3 Flash 各 $100；**新增 API 访问** |
| **Pro** | $20 | $110 | ≈100K | **解锁全部旗舰 + Claude Opus 4.8** |
| **Max** | $100 | $150（优惠后 ~$300） | ≈219K | 全部模型 + 更高速率 + 优先支持 |
| **Max 10× / 20×** | $100 / $200 | $150 / $300 | ≈219K / 437K | 速率限制更高 |
| **MOAT** | $10/月 或 $60/年 | 按模型分配 | — | 年付档 |
| ~~Provider API~~ | ~~$15~~ | 按量付费零加价 | — | **公开页已消失，现行 MOAT $10/月·$60/年，待核** |
| **Teams** | $40 | 共享额度池 | ≈35K/月 | 团队协作 + API + 优先支持 |

- 免费：Glyph Cluster、Flint（各 up to 1,000 req/天）。
- ⚠️ 实测提醒：**多人反馈首字延迟 10–40 秒、下午固定变慢；有 GOAT 扣费与套餐额度对不上的报告**，建议逐笔核对账单。

---

### 2.6 Atlas Cloud Coding Plan（atlascloud.ai）—「机制最像主打四家的竞品」

**复核 2026-11-30** ｜ 计量：points（输入 token × 输入倍率 + 输出 × 输出倍率），双轨「周额度（周一 00:00 UTC 重置）+ 月总额」，任一达到即暂停；比按量付费省 35–50%。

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
- 倍率示例：`deepseek-v4.1-flash` 0.5/1.98（省 50%）、`glm-5.3-flash` 0.4/3.96、`kimi-k2.7-code` 1.72/7.26。
- **黑五文案**：「Get up to 20% extra credits when you top up」，倒计时 `--d--h--m--s` 空占位、无日期；属充值加赠，不是套餐折扣。
- 客户端覆盖最广：Claude Code、Cursor、Cline、Codex CLI、Roo Code、Kilo Code、OpenCode、OpenClaw 等 20+。
- 全站唯一公开全部 token 倍率表。

---

### 2.7 FreeBuff（freebuff.com）—「广告补贴型，按小时计量」

**复核 2026-11-30** ｜ 计量：**小时**（1 session = 1 小时、会话内消息无限；3 倍率模型 1 小时扣 3 小时）；每日额度本地午夜重置，不结转；广告（标 Sponsored）支付模型成本。

| 套餐 | 月价 | 每日补充额度 | 月赠 |
| :--- | ---: | ---: | ---: |
| **Free** | $0 | **30 小时**（DS-V4.1-Flash 约 15h/日，或 Fast 10h） | — |
| **Starter** | $8 | 50 小时 | 30 小时 |
| **Plus** | $25 | 80 小时 | 50 小时 |
| **Pro** | $60 | 130 小时 | 100 小时 |

- 付费档解锁 GPT-6 Luna、Claude Haiku 5.5、Muse Spark 1.3、Muse Ember、GPT-6.1 Terra 等（Terra 另标 Promotional 1h/日，解锁 ≠ 足量）。
- 促销行：**DeepSeek V4.1 Flash Efficient（51 hrs）**、GPT-6.1 Terra 1h。
- **「Unlimited」区 5 款**：Beam 1.0、Nemotron 3.5 Lightning、Glyph Cluster、Solar Pro 4、Solar Mini 4（11.29 复核为并集）。
- **账号口径**：**11/3 前创建的账号**保留其他模型至下线（新账号按当前目录）。
- 优势：全场最慷慨免费层 + 自带 agent 产品。风险：无 token 费率，额度受服务器负载动态调整；Fair-use 可在未用完时暂停会话（⚠️ **ZDR 极高风险，严禁传敏感代码**）。

---

## 三、⚠️ 避坑 / 缩水 / 低性价比警示专区

> [!CAUTION]
> 以下平台或存在**同价严重缩水、存续性存疑、编程性价比极低或黑箱路由**问题，已从主推阵营移入本专区，供订阅前排雷参考。

### 3.1 Charm Hyper（hyper.charm.land）— ⚠️ 1★（改版同价缩水 7 倍）

**复核 2026-11-30（仅 `/v1/models`）** ｜ 计量：Hypercredits（1 credit ≈ 5¢）；Shred 档**周刷新**（周日 00:00 UTC）+ 5h 滚动窗限流 + 2–12 路并发限制；Bundle 永不过期；只卖开源模型，含自研路由模型 Prism。目录 **19 款**。

| 档位 | 月价 | 额度 | 5h 上限 |
| :--- | ---: | :--- | ---: |
| **Free** | $0 | 100 credits/月（注册赠 ≈$5） | — |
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

### 3.2 DeepAI（deepai.com）—「通用全家桶，编程非核心」

**复核 2026-11-30** ｜ 计量：Theos 每 24h 刷新，不结转；按次扣费（GPT-6.2 Astra ≈50 Theos/次、Claude Opus 5.5 ≈15 Theos/次）；超额走预付钱包；承诺「价格永不上涨」，Pro 不可退款。

| 套餐 | 月付 | 年付 | DeepAI Code 每日 Theos |
| :--- | ---: | ---: | ---: |
| **Free** | $0 | — | 250 |
| **Pro** | $9.99 | $89.99（$7.5/月） | 450 |
| **Mega** | $29.99 | $269.99 | 475 |
| **Giga** | $99.99 | $899.99 | 500 |

- **定位提醒**：优势在于全场唯一免费档可碰顶级旗舰（250 Theos/天 ≈ 5 次 Astra 或 16 次 Opus）+ 多媒体全家桶；但**档位间编程额度几乎不涨（450→475→500）**，Mega/Giga 溢价买的是多媒体额度，**纯编程切勿买高档位**。
- **黑五活动（12/04 07:59 北京截止）**：优惠码 `BLACKFRIDAY` 享 **30% off** —— 首月 Pro **$6.99** / Mega **$20.99** / Giga **$69.99**；首年 Pro **$62.99** / Mega **$188.99** / Giga **$629.99**。官方 HTML `data-ends=2026-12-03T23:59:00Z`。

---

### 3.3 黑箱平台预警

> [!WARNING]
> 以下平台因社区差评或稳定性极差，建议远离：
> - **xKiro（2★）**：被指存在降智 / 暗中路由问题。
> - **OpenStarry（1★）**：套餐结构两周内翻改三次，社区反馈「模型造假、额度缩水」。

---

## 四、海外新兴高性价比 Coding / Agent 订阅（4 家）

> **复核 2026-12-02（全网检索增补）**：以下 4 家为海外开发者社区（Cline / Roo Code / OpenCode 生态）高频使用的高性价比订阅制服务商，主打**隐私零留存、每周大流量开源池或无速率限制加赠**，与前文 9 家形成互补。

| 平台 | 综合评分 | 核心档位与价格 | 计费与额度机制 | 核心优势 | 注意事项 / 边界 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[Synthetic](https://synthetic.new/pricing)** | **85 / 4.3★** | **Go `$9/月`** · **Standard `$30/月`**（官网 12/02 实采） | 额度**按周再生** + 折扣模型费率；超额支持按 API 价继续用 | 专为编程 Agent 优化；含 Web Search API、Fast/Infinite 模式（5× 并发）与隐私托管 | 仅覆盖开源/托管模型，无 Claude/GPT 旗舰 |
| **[Kilo Pass](https://kilo.ai/pricing)** | **78 / 3.9★** | **Starter `$19/月`** · **Pro `$49/月`** · **Expert `$199/月`** | 1:1 转为付费 credits + **连续订阅额外赠最高 40%–50% bonus**（如 `$19` 最高可用 `~$26.60`） | **无日/周/月速率限制**；通吃 Kilo IDE/CLI/Gateway 500+ 模型按官方刊例扣 | 官网明确对信用购买收 **5% 手续费**（如 `$20` 实付 `$21`） |
| **[NanoGPT Pro](https://nano-gpt.com/subscription)** | **82 / 4.1★** | **Pro `$12/月`**（原 `$8/月` 已调价） | 每周 **60M 输入 token** 开源模型池 + 每日 100 张图 + 其它文本模型 5% 折扣 | 周配额极大，适合高频重度跑开源代码模型 | Claude/GPT/Gemini 闭源旗舰仍按 PAYG 余额扣费，不在 60M 池内 |
| **[Chutes.ai](https://chutes.ai/pricing)** | **77 / 3.9★** | **Plus `$10/月`** · **Pro `$20/月`** | 捆绑每日请求配额 + 超额 PAYG 享 **6% / 10% 折扣** | **硬件级 TEE 隐私推理**（DeepSeek V4.1 Flash / GLM-5.3 / Qwen3.8 / Kimi K3 等） | 主打开源无审查/TEE，具体每日配额细节需登录后在控制台核对 |
