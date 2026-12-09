<div align="center">

# ⚡ ai-subscription — 高性价比 AI 订阅制精选榜

**专注追踪高性价比第三方 Coding Plan、AI 编程工具订阅、6 维度客观评分与避坑红黑榜**

[![Last Reviewed](https://img.shields.io/badge/数据复核-2026--12--09-2563eb?style=for-the-badge)](./changelog.md#2026-12-09-复核)
[![Synced](https://img.shields.io/badge/专题同步-2026--12--09-6366f1?style=for-the-badge)](./changelog.md)
[![Focus](https://img.shields.io/badge/聚焦方向-Coding%20Plan%20%2F%20订阅制-10b981?style=for-the-badge)](#-红黑榜与自研评分体系)
[![Avoid Pitfalls](https://img.shields.io/badge/避坑专栏-缩水与暗倍率预警-dc2626?style=for-the-badge)](./docs/coding-plans.md#三-避坑--缩水--低性价比警示专区)

[💎 海外 12+2 家详表](./docs/coding-plans.md) · [🇨🇳 国内 9 家独立评分榜](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) · [📊 5 家全量模型对照](./docs/models-matrix.md) · [🛡️ 活动与避坑](./docs/deals-and-risks.md) · [📋 OpenKodo 价目](./openkodo-models.md) · [📝 变更记录](./changelog.md)

</div>

> [!IMPORTANT]
> **2026-12-08 核心速报**（逐项实查与扣分明细见 [changelog.md](./changelog.md#2026-12-08-复核)）
> - 📊 **6 维重算总览（12 家在售 + 2 家移出 · 暂无 S 级）**：`OpenCode Go (85)` 领跑 A 级（补 `10/16` Console 泄密 & `01` 月封号史）> `Ollama (82)` = `Atlas (82)` = `Kilo (82)` > `Synthetic (80)` > `OpenDesign (78, B级)` > `NanoGPT (76, B级)` > `CodingPass (73, B级)` > `CommandCode (63, 降 C 级，Terms 仅保 1:1/不结转)`。
> - ⚠️ **避坑与停售警示**：**Chutes.ai** 已停月付订阅转纯按量；**FreeBuff（`58`）**与 **DeepAI（`56`）**因广告画像/GitHub 人工审查/可授权出售训练数据降至 ⚠️ 避坑；**OpenKodo** 清空评分明确不推荐（Go 踢出 GPT+FlashX、Pro 砍 `67%–88%`、`Haiku 4.69×`）。
> - 🟢 **12 月后续窗口**：`12/10` 腾讯云旧版 Flash 4 ID 下线 · `12/15 12:00` 腾讯云个人折抵 · `12/25` CodingPass 早鸟涨价前截止 · `12/31` Copilot Fusion 30% off / 腾讯云 Hy4 · **Z.ai GLM** 季 8 / 年 7 折。

<details>
<summary><b>🔎 展开查看：12/05 全网增量历史快照 &amp; 12/03 接口技术细节 &amp; 已截止归档</b></summary>

- **12/05 全网增量 & 实测存档**：**OpenKodo** 修复「阴阳账单」（`Used == 实扣` `1.00×`），目录曾扩至 `40` 款（`16 chat + 24 video`，新增 `HappyHorse 1.1` / `MiniMax-H3` 仅钱包）；`17:46` 测出 `Flash Eco` 修复为 `1.00×`、`astra` `3.25×`、`MiniMax-M4` 上调 `$1.05/$4.05`；**OpenCode Go** `31` 款（`Kimi K3.1 Pro` 调至 `$60/$120`）；**CodingPass** `27→24` 款（`DS 1017` Plus 翻倍至 `17,700/5h`）；**Atlas Cloud** `qwen3.8-max` 上调 `3.96/11.88`；**OpenDesign** 旗舰池 `18→22` 款、黑五 `blackFridayEnd` 清空。
- **OpenKodo（`12/03` 双轮对比）**：`00:13Z` 接口曾 36 款、`02:44Z/03:05Z` 接口 32 款 vs 官网 `/models` 36 行（含 `glm-5.2` 与 3 款 `MiniMax`）；前端 JS（`index-DucM56XJ.js`）可见 `Math.round(cost × credit_multiplier)` 公式。
- **OpenDesign Go 窗口补充**：官方计费页明确 Go 同时有 `5h` 与 `7d` 窗口（Flash 1017 最高 `$10/5h`、`$30/7d`；Flash Eco `$18/5h`、`$55/7d`），站内与 API 共用额度。
- **已截止归档（勿再按促销价预算）**：OpenCode Gemini 4 Argon 50% off（11/30）；Swarms Cloud（`12/02 PT`）；AppSumo（`12/02 02:00`）；DeepAI `BLACKFRIDAY`（`12/04 07:59`）；OpenDesign 黑五（`12/05 00:00`）。

</details>

---

### 🏆 12 家在售 Coding Plan 6 维度评分 & 价格象限（+ 2 家停售/清零避坑）

![12 家 Coding Plan 6 维度评分与价格象限](./assets/coding-plan-scores.svg)

---

## 🏆 红黑榜与 6 维度评分体系

<details>
<summary><b>📐 展开查看：6 维度客观评分体系（满分 100 分，折算 1★–5★）</b></summary>

不盲从外部单一榜单，本仓库按 **2026-12-04 实测口径** 从以下 6 个维度独立评分（外部 [AIPlanHub](https://github.com/HsMirage/AIPlanHub) 星级仅作旁注参考）：
1. **杠杆与性价比（25 分）**：月费换算等效额度倍数或周/日流量体量。
2. **透明度与可预期性（20 分）**：倍率/额度矩阵是否全公开、页面与接口是否自洽。
3. **稳定性与履约口碑（15 分）**：历史缩水/下架频率、延迟表现与账单一致性。
4. **模型覆盖与旗舰能力（15 分）**：开源主力（DS/GLM/Kimi/Qwen）及 Claude/GPT 旗舰覆盖度。
5. **生态兼容与并发（10 分）**：多客户端支持、并发上限、无速限特性。
6. **🆕 主体合规与数据安全（15 分）**：海外有实体 `13–15` > 国人出海有实体 `10–12` > 海外无实体 `7–9` > 国人无实体 `3–6`（结合 ZDR/TEE/广告风险微调）。

- **S 级（88–100 / 4.4★–5★）** · **A 级（80–87 / 4.0★–4.3★）** · **B 级（70–79 / 3.5★–3.9★）** · **C 级/观察（60–69 / 3.0★–3.4★）** · **⚠️ 避坑（<60 / ≤2.9★）**

</details>

| 梯队 | 平台 | 6 维评分 | 主体 / 阵营 | 推荐档位 & 价格 | 核心亮点 / 实测扣分项 |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 🥈 **A 级** *(领跑)* | [**OpenCode Go**](./docs/coding-plans.md#22-opencode-console-goopencodeai最透明的额度矩阵-45) | **85 / 4.3★**<br/><sub>(外部 4.5★)</sub> | `Anomaly Innovations, Inc.`<br/><sub>海外开源生态</sub> | Go `$10/月` / Teams `$20/人` | 美国实体 + 矩阵全公开 + GLM-5.3 `$200` 池；⚠️ **`10/17` Console `1.4%` Key 泄露史、`01` 月 Anthropic OAuth 封号、缺 `x-opencode-session` 缓存失效、误封续费/免费限客户端** |
| 🥈 **A 级** | [**Ollama Cloud**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档) | **82 / 4.1★** | `Ollama Inc.`<br/><sub>美国实体（NCP 托管）</sub> | Pro `$20/月`（年付 `$16.67`） | **`$20→$60`（`3×` 额度）+ 严格 ZDR + 本地免费无限** + 谷时半价；仅 `26` 款开源、Pro `3` 并发 |
| 🥈 **A 级** | [**Atlas Cloud**](./docs/coding-plans.md#26-atlas-cloud-coding-planatlascloudai机制最像主打四家的竞品) | **82 / 4.1★** | `Atlas Cloud AI Inc.`<br/><sub>华人出海/纽约实体</sub> | Lite `$20/月` | **全站唯一公开全部 token 倍率表**、20+ 客户端；BF 加赠已下线、周一 `00:00 UTC` 双帽不结转、算式缺缓存价 |
| 🥈 **A 级** | [**Kilo Pass**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档) | **82 / 4.1★** | `Kilo Code Inc.`<br/><sub>海外商业实体</sub> | Starter `$19/月` | **无速率限制** + 最高 40–50% 续订加赠 + 500+ 模型；收 `5%` 手续费、赠额当月过期、付费额 `12` 个月过期 |
| 🥈 **A 级** | [**Synthetic**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档) | **80 / 4.0★** | 实体未披露（Terms JS）<br/><sub>海外独立团队</sub> | Go `$9/月` / Standard `$30/月` | 周再生 + `5×` 并发 + Web 搜索；⚠️ **实查最长 `14 天` 日志留存**（非 0 秒 ZDR）、`~3.4h +2%` 慢速再生 |
| 🥉 **B 级** | [**OpenDesign**](./docs/coding-plans.md#21-opendesignopen-designai设计-agent--编码混合-39) | **78 / 3.9★**<br/><sub>(外部 5★)</sub> | `Powerformer, Inc.`<br/><sub>上海 VC 背书</sub> | Go `$10/月`（年付 `$7/月`） | 不限人数 + 上海实体；⚠️ **扣分：模型页“闲时再降 50%”与 FAQ“全天固定费率”冲突、$220 靠 Eco、标准 Flash 仅 `$30/7d`** |
| 🥉 **B 级** | [**NanoGPT Pro**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档) | **76 / 3.8★** | `NanoGPT LLC`<br/><sub>海外商业实体</sub> | Pro `$12/月` | **60M/周**开源池 + 100 图/天；⚠️ **扣分：缓存输入全额计入额度、`17` 款模型按 `2×` 计费、指定节点切走 PAYG** |
| 🥉 **B 级** | [**CodingPass**](./docs/coding-plans.md#24-codingpasscodingpassaiclaude-旗舰中心) | **73 / 3.7★** | 未公开注册实体<br/><sub>海外第三方转售</sub> | Plus 早鸟 `$30/月` | 含部分 Gemini 4 / Grok 4.7 / Kimi K3；⚠️ **官网公司栏空白、`SOC 2: not yet`、默认 OpenAI 广告像素回传邮箱哈希/订单、Go 开源限 `$40/月`、并发含 Subagent、12/26 涨价** |
| 🟡 **C 级** | [**CommandCode**](./docs/coding-plans.md#25-commandcodecommandcodeai激进低价--充值结转-3563--32--c-级观察) | **63 / 3.2★**<br/><sub>(外部 3.5★)</sub> | `Langbase, Inc.`<br/><sub>海外创业公司</sub> | GO `$1` / GOAT `$10` / Pro `$20` | 免费档各 1K/天；⚠️ **Terms 明文仅保 `1:1` 额度、未用不结转、赠额随时无通知撤销、JAMS 仲裁、`/internal/usage` 失真、#392 缓存暴扣、售后慢、加收手续费** |
| ⚠️ **避坑** | [**FreeBuff**](./docs/coding-plans.md#35-freebufffreebuffcom-避坑无-zdr--广告画像--人工审查--数据可售卖58--29) | **58 / 2.9★** | `Freebuff, Inc.`<br/><sub>海外 YC 团队</sub> | Free `$0` / Starter `$8` | **30 小时/天**免费层；⚠️ **隐私条款明文：Prompt+击键/焦点用于广告、`GitHub` 仓库含人工审查、VPN 切训练档且数据可授权/出售第三方** |
| ⚠️ **避坑** | [**DeepAI**](./docs/coding-plans.md#32-deepaideepaicom-避坑数据可售卖给第三方训练-ai--deepai-code-无-api--不退款56--28) | **56 / 2.8★** | `Deep AI, Inc.`<br/><sub>海外老牌实体</sub> | Pro `$9.99/月` | 免费可碰旗舰；⚠️ **隐私条款数据可授权第三方训练 AI 与定向广告/出售、DeepAI Code 不含 API、超额另扣费、`450→500` 几乎不涨、严格不退款** |
| ⚠️ **避坑** | [**Charm Hyper**](./docs/coding-plans.md#31-charm-hyperhypercharmland--1改版同价缩水-7-倍) | **37 / 1.9★**<br/><sub>(外部 1★)</sub> | `Charmbracelet, Inc.`<br/><sub>海外开源厂商</sub> | Shred Diet `$10/周` | **10.16 改版缩水约 7 倍**、JS 空壳、Shred 存续性存疑 |
| 🚫 **避坑** | [**OpenKodo**](./docs/coding-plans.md#34-openkodoopenkododev-避坑硬限额回滚--暗倍率反弹已清空评分) | **— / 🚫 避坑**<br/><sub>(已清空评分·移入避坑专区)</sub> | 未公开注册实体<br/><sub>疑似华人团队（`@yunna11` 认领）</sub> | Lite `$4.99` / Go `$9.9` / Pro `$19.9` / Max `$99` | 🚫 **明确不推荐购买**：`12/07` `allowances_enforced: true` 硬限额回滚、Go 踢出 GPT+FlashX（`402`）、Pro 砍 `67%–88%`、`Haiku` `4.69×`、24 视频全踢出套餐 |
| ⚫ **停售** | [**Chutes.ai**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档) | **— / ⚫ 停售**<br/><sub>(原 75·已停月付订阅)</sub> | `Chutes Global Corp.`<br/><sub>去中心化算力</sub> | ~~Plus `$10` / Pro `$20`~~<br/>→ 纯 PAYG | ⚫ **已取消全部月付订阅制**：官网 `chutes.ai/pricing` 已改为纯按 token 付费（无订阅/无最低消费）+ GPU 按秒计费，移出订阅评分榜 |

<details>
<summary><b>📊 展开对比图：为什么 OpenCode Go 排第一（85 分）而 OpenKodo 明确不推荐购买？（含 11/26–12/07 每日变动详单）</b></summary>

![OpenCode Go vs OpenKodo 变更频率与透明度全景对比](./assets/opencode-vs-openkodo.svg)

![OpenKodo 11/26–12/07 每日变动详单](./assets/openkodo-timeline-1126-1206.svg)

</details>

---

## 🇨🇳 国内 9 家 Coding Plan 独立评分榜（含 IDE 配套加分）

> 国内已全面转向 **Token Plan（积分 / Credits / 月池）+ 峰谷时段倍率 + 自研 IDE 协同**，与海外 12 家双轨独立打分，避免美元/人民币与计费机制混评失真。完整细则与**旗舰 / 主力 / 实惠**三层额度对照见 👉 [ide-and-domestic.md](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力)。

![国内 9 家 Coding Plan 独立 6 维评分对比](./assets/domestic-coding-plan-scores.svg)

| 排名 | 平台 | 等级 / 总分 | 主力定价 | 旗舰 / 主力 / 实惠分层与核心机制 | 生态 / IDE 配套 |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **1** | [**智谱 GLM Coding Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **A / 85** | `Lite ¥118 / Pro ¥538 / Max ¥1,078`（季8年7折） | **`GLM-5.4`** 系数 `4.6/1.1/16`（等效 `1.5× GLM-5.3`）；`5.3-Flash` 5 折；非工作日 `14–18点` 半价积分 | `ZCode` / `AutoClaw` |
| **2** | [**阿里云百炼 Token Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **A / 84** | `Lite ¥39 / Standard ¥139 / Pro ¥499` Credits | 首发 **`Qwen4-Max`**（系数最高），Pro `6–8` 并发 & 超额 88 折；**须配 `sk-sp-` 专属 Key** | **通义灵码 + Qoder (`Quest`)** |
| **3** | [**小米 MiMo Token Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **A / 84** | `Lite ¥39 (41亿) – Max ¥659 (820亿)`（首购/年 88 折） | **无 5h 限流**；`ultraspeed`（10× Pro）**仅 Pro/Max 可用**；`0–8点` `0.8×`；**耗尽即停不扣余额** | 兼容 Claude Code / OpenCode |
| **4** | [**腾讯云 Token Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B+ / 79** | 通用 `¥39–¥599` / Hy `¥28–¥468` | `12/04–12/15` 享 Hy4 5 折 / 托管 DS Flash 3 折；⚠️ **个人版仅限 1 个 API Key** | **CodeBuddy + WorkBuddy** 统一积分 (`10/10`) |
| **5** | [**阶跃星辰 Step Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B+ / 79** | `Plus ¥99 (1,600M) / Pro ¥199 / Max ¥399` Credit | `1元=1M` 月池；**`Step 5` 工作日高峰 `2×`**；原 `Mini` 与 `¥699` 停新购；加油包 `¥49/¥99` | StepFun Studio / API |
| **6** | [**Kimi Code（Coding Plan）**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B+ / 78** | `Plus ¥99 / Pro ¥199 / Max ¥699 / Ultra ¥1,399` | **`Go ¥49` 不含 Kimi Code**；取消周限改 **`5h + 共享月池`**；Ultra `28×` Agent 额度与 4 并发 | 原生 **Kimi Code** 工具链 |
| **7** | [**火山引擎方舟 Coding Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B / 77** | `Lite ¥49（首月 ¥9.9）/ Pro ¥200（首月 ¥49.9）` | 含 Auto 调度；**实测请求倍率：Doubao `1×` · DeepSeek `2×` · GLM/Kimi 旗舰 `5×`** | **字节 Trae CN 全免费** |
| **8** | [**MiniMax M Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B / 75** | 海外 `$22 / $55 / $132 / $200`（国内 `Go ¥49起`） | 全模态按 Token；`Go` 不含 `H3 Video`；**`Scale` 无 5h 限**仅周限 | **MiniMax Code** 多端 |
| **9** | [**百度千帆 Token Plan**](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力) | **B- / 70** | `Mini ¥4.9 / Lite ¥39–40（首月 ¥19.9）/ Pro ~¥99.9` | Token + 积分双轨、无周硬帽；依赖大促/闲时活动，常驻续费落差大 | **文心快码 Comate（标准免费）** |

---

## 🧭 10 秒选型决策树

```mermaid
flowchart LR
    Start(["🎯 10 秒选型入口"]) --> Q1{"💰 月度预算"}

    Q1 -->|"$0 零成本"| Free["🆓 OpenCode 免费(限客户端) · 文心快码<br/>AWS Kiro Free · Ollama 本地"]
    Q1 -->|"$9–$12 入门高性价比"| Low{"⚙️ 核心偏好"}
    Q1 -->|"$19–$30 进阶与旗舰"| Mid{"🚀 主要需求"}
    Q1 -->|"IDE 原生 / 企业"| IDE["💻 Copilot (Fusion 30% off) · AWS Kiro<br/>Grok Build(原Cursor) · Windsurf · CodeBuddy · Trae"]
    Q1 -.->|"⚠️ 避坑 / 慎入"| WarnBox["🚫 OpenKodo(硬限额/暗倍率) · ⚠️ Charm(37)<br/>⚠️ FreeBuff(58 无ZDR可售) · DeepAI(56) · 🟡 CommandCode(63)"]

    subgraph Tier10 ["💎 $9–$12 档 · 极客主力（A/B 级）"]
        direction TB
        OC["🥈 OpenCode Go · 85/4.3★<br/>$10 · 31款/美国实体(CLI存Key防Console泄密)"]
        SYN["🥈 Synthetic Go · 80/4.0★<br/>$9周再生(+2%/3.4h) · 最长14天留存"]
        OD["🥉 OpenDesign Go · 78/3.9★<br/>$10→标准Flash $30/周 · 无日常闲时半价"]
        NANO["🥉 NanoGPT Pro · 76/3.8★<br/>$12/月 · 60M周池(含缓存/17款2×)"]
    end

    subgraph Tier20 ["🔥 $19–$30 档 · 旗舰与生态（A/B 级）"]
        direction TB
        OLL["🥈 Ollama Cloud Pro · 82/4.1★<br/>$20→$60额度 · 严格ZDR+本地无限"]
        AC["🥈 Atlas Cloud Lite · 82/4.1★<br/>$20 · 纽约实体/倍率全公开"]
        KILO["🥈 Kilo Pass Starter · 82/4.1★<br/>$19 · 无速限+最高50%续订加赠"]
        ZAI["🥈 Z.ai GLM Plan<br/>年付7折 · GLM-5.4 1.5×额度"]
        CP["🥉 CodingPass Plus · 73/3.7★<br/>$30早鸟 · Claude+Gemini4/Grok(隐实体)"]
    end

    Low -->|"透明矩阵 + 明确美国实体"| OC
    Low -->|"14天上限隐私 / 周再生"| SYN
    Low -->|"多人不限席 + 团队工作空间"| OD
    Low -->|"60M/周开源大流量"| NANO

    Mid -->|"严格ZDR + $60开源池/本地混合"| OLL
    Mid -->|"精算倍率 + 20+客户端"| AC
    Mid -->|"无速限 + 500+模型加赠"| KILO
    Mid -->|"GLM-5.4 / 国内生态"| ZAI
    Mid -->|"Claude旗舰 + Gemini4/Grok4.7"| CP

    classDef entry fill:#4f46e5,stroke:#4338ca,color:#ffffff,stroke-width:2px,rx:12,ry:12;
    classDef gate fill:#f8fafc,stroke:#64748b,color:#0f172a,stroke-width:1.5px;
    classDef free fill:#ecfdf5,stroke:#10b981,color:#065f46,stroke-width:1.5px;
    classDef silver fill:#f0f9ff,stroke:#0ea5e9,color:#0c4a6e,stroke-width:1.5px;
    classDef bronze fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef warn fill:#fef2f2,stroke:#ef4444,color:#7f1d1d,stroke-width:1.5px;
    classDef ide fill:#fef3c7,stroke:#f59e0b,color:#78350f,stroke-width:1.5px;

    class Start entry;
    class Q1,Low,Mid gate;
    class Free free;
    class OC,SYN,OLL,AC,KILO,ZAI silver;
    class OD,NANO,CP bronze;
    class WarnBox warn;
    class IDE ide;
```

---

## 📂 仓库文档导航

| 文档 | 内容说明 | 适合场景 |
| :--- | :--- | :--- |
| **[docs/coding-plans.md](./docs/coding-plans.md)** | **12 家在售 Coding Plan + 避坑/停售全量详表** | 查具体档位价格、5h/周/月上限、暗倍率预警、隐私条款陷阱与黑箱避坑 |
| **[docs/models-matrix.md](./docs/models-matrix.md)** | **主流 5 家全量模型价目与热门模型横向对照** | 一页对比 OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / OpenKodo 模型额度与倍率 |
| **[docs/ide-and-domestic.md](./docs/ide-and-domestic.md)** | **国际 IDE 编程工具 + 国内 Coding Plan + 免费额度速查** | 对比 AWS Kiro、Copilot、Grok Build、Z.ai GLM、通义灵码、CodeBuddy、Trae 等 |
| **[docs/deals-and-risks.md](./docs/deals-and-risks.md)** | **活动时间线 · 选型矩阵 · 话术避坑 · 待核清单 · 历史缩水记录** | 盯紧截止日期、年付前查平台缩水黑历史、识别虚假黑五话术 |
| **[openkodo-models.md](./openkodo-models.md)** | **附录：OpenKodo 全量模型价目与暗倍率对照表** | 查 OpenKodo 逐模型基准价、`credit_multiplier` 暗倍率与有效单价 |
| **[changelog.md](./changelog.md)** | **订阅制专题变更记录** | 只看每轮复核真实发生了哪些价格、额度或目录变动 |

---

## 🔄 维护与口径说明

- **聚焦范围**：本仓库仅维护**高性价比订阅制 Coding Plan、AI 编程工具订阅及配套活动/避坑**，不收录纯按量 API 中转、GPU 算力云或大厂通用消费级订阅。
- **严谨口径**：严格区分「官方确认」与「待核 / 第三方宣传」；遇到页面 JS 空壳（如 OpenKodo、Charm Hyper）以官方公开接口与前端源码为准；历史缩水记录独立留档，年付前务必先查。
- **上游来源**：核心数据提取自 [jundestiny-bit/ai_event](https://github.com/jundestiny-bit/ai_event) 并于 `2026-12-08` 完成官方条款/计费页与接口实时复核，外部评分参考 [AIPlanHub](https://github.com/HsMirage/AIPlanHub)。
