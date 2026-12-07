<div align="center">

# ⚡ ai-subscription — 高性价比 AI 订阅制精选榜

**专注追踪高性价比第三方 Coding Plan、AI 编程工具订阅、6 维度客观评分与避坑红黑榜**

[![Last Reviewed](https://img.shields.io/badge/数据复核-2026--12--08-2563eb?style=for-the-badge)](./changelog.md#2026-12-08-复核)
[![Synced](https://img.shields.io/badge/专题同步-2026--12--08-6366f1?style=for-the-badge)](./changelog.md)
[![Focus](https://img.shields.io/badge/聚焦方向-Coding%20Plan%20%2F%20订阅制-10b981?style=for-the-badge)](#-红黑榜与自研评分体系)
[![Avoid Pitfalls](https://img.shields.io/badge/避坑专栏-缩水与暗倍率预警-dc2626?style=for-the-badge)](./docs/coding-plans.md#三-避坑--缩水--低性价比警示专区)

[💎 14 家套餐详表](./docs/coding-plans.md) · [📊 5 家全量模型对照](./docs/models-matrix.md) · [💻 IDE 与国内方案](./docs/ide-and-domestic.md) · [🛡️ 活动与避坑](./docs/deals-and-risks.md) · [📋 OpenKodo 价目](./openkodo-models.md) · [📝 变更记录](./changelog.md)

</div>

> [!IMPORTANT]
> **2026-12-08 核心速报**（详情见 [changelog.md](./changelog.md#2026-12-08-复核)）
> - ⚠️ **OpenDesign 核实后下调评分至 `78 / 3.9★`（A 级 → B 级）**：`12/08` 实查证实 [模型页](https://corouter.open-design.ai/zh/models/deepseek-v4-1-flash/) 宣称“立省 78% + 闲时再降 50%”，但 [帮助中心 FAQ](https://open-design.ai/zh/help/faq/) 明文写着“**日常采用全天统一固定费率，不区分高峰与闲时**”；且 Go `$220` 月额度仅针对低优先级 `Eco`，标准 `DeepSeek V4.1 Flash` **每周上限仅 `$30`（`5h $10`，全月 `$120`）**；另有社区曝光扣费仅留 4 位小数向上进一（待核）。
> - 🆕 **Ollama Cloud Plans（`82 / 4.1★` · A 级，全库 `14` 家）**：官网实时确认 `Pay as you go $0` / `Pro $20/月`（`$200/年` · 含 **`$60` 月度云端额度**、`3×` 杠杆、`3` 并发）/ `Max $100/月`（`$300`、`10` 并发）/ `Team $500/月`（`$1,000`）；美欧 NCP 托管 + **严格 ZDR（不记录不训练）**，覆盖 `GLM-5.4`、`DS V4.1 Flash / V4 Pro`（含 `Off-Peak` 半价）、`Kimi K3.1 Pro`、`Ergo` 等 `26` 款开源模型。
> - 🚫 **OpenKodo `12/07` 明确不推荐购买**：接口新增 `allowances_enforced: true`（硬限额全面回滚）；**Go 档（`$9.9`）被移出 GPT 三款（`astra/sol/terra` 恢复 `7.2×` 原价）与 `GLM-5.3-FlashX`**（实测 **`HTTP 402 wallet_required`**）；**Pro 档（`$19.9`）主力模型上限暴砍 `67%–88%`**（`Claude Opus/Sonnet 5.5` `$210→$25`、`MiniMax-M4` `$250→$30`）；新回架 `Haiku 5.5` 暗倍率高达 **`4.69×`**（`$0.47/$2.34`）、`M4` **`1.44×`**；**24 款视频全数转为 `wallet_only`**。维持画中线暂不评分并**明确不推荐购买**。
> - 📅 **今日（`12/07`）到期提醒**：**Grok Build** `@Build` 额度与 **OpenAI Business** 新建窗口最后窗口；**火山方舟 GLM-5.4** 8 折、**腾讯云 `Hy4-preview`** 免费今日截止；**Adobe Firefly**（`12/06`）已截止。
> - 📊 **OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / DeepAI**：`12/07` 复核均无新增价格或目录变动（`OpenDesign` `Motion Week` + 7 折年付、`OpenCode Go` `31` 款、`CodingPass` 早鸟 `12/25` 截止、`Atlas Cloud` `17` 款、`DeepAI` 年付 75 折）。
> - 🟢 **12 月后续窗口**：**腾讯云旧版 Flash 下线**（`12/10`）· **腾讯云个人 Token Plan 折抵**（`12/15 12:00`）· **CodingPass** 早鸟（`12/25`）· **Copilot Fusion / 腾讯云 Hy4**（`12/31`）· **Z.ai GLM** 季 8 / 年 7 折。

<details>
<summary><b>🔎 展开查看：12/05 全网增量历史快照 &amp; 12/03 接口技术细节 &amp; 已截止归档</b></summary>

- **12/05 全网增量 & 实测存档**：**OpenKodo** 修复「阴阳账单」（`Used == 实扣` `1.00×`），目录曾扩至 `40` 款（`16 chat + 24 video`，新增 `HappyHorse 1.1` / `MiniMax-H3` 仅钱包）；`17:46` 测出 `Flash Eco` 修复为 `1.00×`、`astra` `3.25×`、`MiniMax-M4` 上调 `$1.05/$4.05`；**OpenCode Go** `31` 款（`Kimi K3.1 Pro` 调至 `$60/$120`）；**CodingPass** `27→24` 款（`DS 1017` Plus 翻倍至 `17,700/5h`）；**Atlas Cloud** `qwen3.8-max` 上调 `3.96/11.88`；**OpenDesign** 旗舰池 `18→22` 款、黑五 `blackFridayEnd` 清空。
- **OpenKodo（`12/03` 双轮对比）**：`00:13Z` 接口曾 36 款、`02:44Z/03:05Z` 接口 32 款 vs 官网 `/models` 36 行（含 `glm-5.2` 与 3 款 `MiniMax`）；前端 JS（`index-DucM56XJ.js`）可见 `Math.round(cost × credit_multiplier)` 公式。
- **OpenDesign Go 窗口补充**：官方计费页明确 Go 同时有 `5h` 与 `7d` 窗口（Flash 1017 最高 `$10/5h`、`$30/7d`；Flash Eco `$18/5h`、`$55/7d`），站内与 API 共用额度。
- **已截止归档（勿再按促销价预算）**：OpenCode Gemini 4 Argon 50% off（11/30）；Swarms Cloud（`12/02 PT`）；AppSumo（`12/02 02:00`）；DeepAI `BLACKFRIDAY`（`12/04 07:59`）；OpenDesign 黑五（`12/05 00:00`）。

</details>

---

### 🏆 14 家 Coding Plan 6 维度评分 & 价格象限

![14 家 Coding Plan 6 维度评分与价格象限](./assets/coding-plan-scores.svg)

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
| 🥇 **S 级** | [**OpenCode Go**](./docs/coding-plans.md#22-opencode-console-goopencodeai最透明的额度矩阵-45) | **88 / 4.4★**<br/><sub>(外部 4.5★)</sub> | `Anomaly Innovations, Inc.`<br/><sub>海外开源生态</sub> | Go `$10/月` / Teams `$20/人` | 明确美国实体 + 矩阵全公开 + GLM-5.3 `$200` 池；免费限客户端 |
| 🥈 **A 级** | [**Synthetic**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅5-家) | **83 / 4.2★** | 实体未披露（JS）<br/><sub>海外独立团队</sub> | Go `$9/月` / Standard `$30/月` | 周再生额度 + 5× 并发 + **ZDR 零留存**；无闭源旗舰 |
| 🥈 **A 级** | [**Atlas Cloud**](./docs/coding-plans.md#26-atlas-cloud-coding-planatlascloudai机制最像主打四家的竞品) | **82 / 4.1★** | `Atlas Cloud AI Inc.`<br/><sub>华人出海/纽约实体</sub> | Lite `$20/月` | **全站唯一公开全部 token 倍率表**、20+ 客户端；仅 17 款纯开源 |
| 🥈 **A 级** | [**Kilo Pass**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅5-家) | **82 / 4.1★** | `Kilo Code Inc.`<br/><sub>海外商业实体</sub> | Starter `$19/月` | **无速率限制** + 最高 40–50% 续订加赠 + 500+ 模型；充值收 5% 手续费 |
| 🥈 **A 级** | [**Ollama Cloud**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅5-家) | **82 / 4.1★** | `Ollama Inc.`<br/><sub>美国实体（NCP 托管）</sub> | Pro `$20/月`（年付 `$16.67`） | **`$20→$60`（`3×` 额度）+ 严格 ZDR + 本地免费无限** + 谷时半价；仅开源模型、Pro `3` 并发 |
| 🥈 **A 级** | [**NanoGPT Pro**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅5-家) | **81 / 4.1★** | `NanoGPT LLC`<br/><sub>海外商业实体</sub> | Pro `$12/月` | **60M/周**开源超大输入池 + 100 图/天；闭源旗舰走 PAYG |
| 🥉 **B 级** | [**OpenDesign**](./docs/coding-plans.md#21-opendesignopen-designai设计-agent--编码混合-39) | **78 / 3.9★**<br/><sub>(外部 5★)</sub> | `Powerformer, Inc.`<br/><sub>上海 VC 背书</sub> | Go `$10/月`（年付 `$7/月`） | 不限人数 + 上海实体；⚠️ **扣分：模型页“闲时再降 50%”与 FAQ“全天固定费率”冲突、$220 靠 Eco、标准 Flash 仅 `$30/7d`** |
| 🥉 **B 级** | [**CodingPass**](./docs/coding-plans.md#24-codingpasscodingpassaiclaude-旗舰中心) | **75 / 3.8★** | 未公开实体<br/><sub>海外第三方转售</sub> | Plus 早鸟 `$30/月` | 含 **部分 Gemini 4 / Grok 4.7 / Kimi K3**；并发仅 `2–4` 路、实体未公开、12/26 涨价 |
| 🥉 **B 级** | [**Chutes.ai**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅5-家) | **75 / 3.8★** | `Chutes Global Corp.`<br/><sub>海外商业实体</sub> | Plus `$10/月` / Pro `$20/月` | **TEE 硬件级隐私**开源推理 + 超额 6%–10% 折扣；日配额透明度待核 |
| 🥉 **B 级** | [**CommandCode**](./docs/coding-plans.md#25-commandcodecommandcodeai激进低价--充值结转-35) | **72 / 3.6★**<br/><sub>(外部 3.5★)</sub> | `Langbase, Inc.`<br/><sub>海外创业公司</sub> | GO `$1` / GOAT `$10` / Pro `$20` | 充值永不过期 + 解锁旗舰；下午延迟 10–40s、账单异常反馈 |
| 🟡 **C 级** | [**FreeBuff**](./docs/coding-plans.md#27-freebufffreebuffcom广告补贴型按小时计量) | **68 / 3.4★** | `Freebuff, Inc.`<br/><sub>海外 YC 团队</sub> | Free `$0` | **30 小时/天**慷慨免费层；⚠️ **广告补贴 ZDR 极高风险严禁传敏感代码** |
| 🟡 **C 级** | [**DeepAI**](./docs/coding-plans.md#32-deepaideepaicom通用全家桶编程非核心) | **64 / 3.2★** | `Deep AI, Inc.`<br/><sub>海外老牌实体</sub> | Pro `$9.99/月` | 仅适合免费/Pro 轻度碰旗舰；高档位编程额度不涨且不退款 |
| ⚠️ **避坑** | [**Charm Hyper**](./docs/coding-plans.md#31-charm-hyperhypercharmland--1改版同价缩水-7-倍) | **37 / 1.9★**<br/><sub>(外部 1★)</sub> | `Charmbracelet, Inc.`<br/><sub>海外开源厂商</sub> | Shred Diet `$10/周` | **10.16 改版缩水约 7 倍**、JS 空壳、Shred 存续性存疑 |
| 🚫 **避坑** | [**OpenKodo**](./docs/coding-plans.md#34-openkodoopenkododev-避坑硬限额回滚--暗倍率反弹已清空评分) | **— / 🚫 避坑**<br/><sub>(已清空评分·移入避坑专区)</sub> | 未公开注册实体<br/><sub>疑似华人团队（`@yunna11` 认领）</sub> | Lite `$4.99` / Go `$9.9` / Pro `$19.9` / Max `$99` | 🚫 **明确不推荐购买（已移入避坑专区）**：`12/07` `allowances_enforced: true` 硬限额回滚、Go 踢出 GPT+FlashX（`402`）、Pro 砍 `67%–88%`、`Haiku` `4.69×`、24 视频全踢出套餐 |

<details>
<summary><b>📊 展开对比图：为什么 OpenCode Go 排第一（88 分）而 OpenKodo 明确不推荐购买？（含 11/26–12/07 每日变动详单）</b></summary>

![OpenCode Go vs OpenKodo 变更频率与透明度全景对比](./assets/opencode-vs-openkodo.svg)

![OpenKodo 11/26–12/07 每日变动详单](./assets/openkodo-timeline-1126-1206.svg)

</details>

---

## 🧭 10 秒选型决策树

```mermaid
flowchart LR
    Start(["🎯 10 秒选型入口"]) --> Q1{"💰 月度预算"}

    Q1 -->|"$0 零成本"| Free["🆓 FreeBuff Free (30h/天)<br/>OpenCode 免费(限客户端) · 文心快码 · AWS Kiro Free"]
    Q1 -->|"$9–$12 入门高性价比"| Low{"⚙️ 核心偏好"}
    Q1 -->|"$19–$30 进阶与旗舰"| Mid{"🚀 主要需求"}
    Q1 -->|"IDE 原生 / 企业"| IDE["💻 Copilot (Fusion 30% off) · AWS Kiro<br/>Grok Build(原Cursor) · Windsurf · CodeBuddy · Trae"]

    subgraph Tier10 ["💎 $9–$12 档 · 极客主力"]
        direction TB
        OC["🥇 OpenCode Go · 4.4★<br/>$10→$60+ · 明确美国实体/GLM-5.3"]
        OD["🥉 OpenDesign Go · 3.9★<br/>$10→标准Flash $30/周 · 宣传与FAQ冲突"]
        SYN["🥈 Synthetic / Chutes · 4.2★/3.8★<br/>$9周再生5×并发 / $10 TEE隐私"]
        NANO["🥈 NanoGPT Pro · 4.1★<br/>$12/月 · 60M/周开源大流量"]
        CC["🥉 CommandCode · 3.6★<br/>GO $1试水 · GOAT $10结转"]
    end

    subgraph Tier20 ["🔥 $19–$30 档 · 旗舰与生态"]
        direction TB
        AC["🥈 Atlas Cloud Lite · 4.1★<br/>$20 · 纽约实体/倍率全公开"]
        OLL["🥈 Ollama Cloud Pro · 4.1★<br/>$20→$60额度 · 严格ZDR+本地无限"]
        KILO["🥈 Kilo Pass Starter · 4.1★<br/>$19 · 无速限+最高50%续订加赠"]
        ZAI["🥈 Z.ai GLM Plan<br/>年付7折 · GLM-5.4 1.5×额度"]
        CP["🥉 CodingPass Plus · 3.8★<br/>$30早鸟 · Gemini4/Grok4.7补全"]
    end

    Low -->|"透明矩阵 + 明确美国实体"| OC
    Low -->|"最高杠杆 + 团队共享"| OD
    Low -->|"ZDR隐私 / TEE硬件隔离"| SYN
    Low -->|"60M/周开源大流量"| NANO
    Low -->|"$1试水 + 充值永不过期"| CC

    Mid -->|"精算倍率 + 20+客户端"| AC
    Mid -->|"严格ZDR + $60开源池/本地混合"| OLL
    Mid -->|"无速限 + 500+模型加赠"| KILO
    Mid -->|"GLM-5.4 / 国内生态"| ZAI
    Mid -->|"要Gemini4/Grok/目录稳定"| CP

    classDef entry fill:#4f46e5,stroke:#4338ca,color:#ffffff,stroke-width:2px,rx:12,ry:12;
    classDef gate fill:#f8fafc,stroke:#64748b,color:#0f172a,stroke-width:1.5px;
    classDef free fill:#ecfdf5,stroke:#10b981,color:#065f46,stroke-width:1.5px;
    classDef gold fill:#eef2ff,stroke:#6366f1,color:#1e1b4b,stroke-width:1.5px;
    classDef silver fill:#f0f9ff,stroke:#0ea5e9,color:#0c4a6e,stroke-width:1.5px;
    classDef bronze fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef ide fill:#fef3c7,stroke:#f59e0b,color:#78350f,stroke-width:1.5px;

    class Start entry;
    class Q1,Low,Mid gate;
    class Free free;
    class OC gold;
    class SYN,NANO,ZAI,CP,AC,OLL silver;
    class OD,CC,KILO bronze;
    class IDE ide;
```

---

## 📂 仓库文档导航

| 文档 | 内容说明 | 适合场景 |
| :--- | :--- | :--- |
| **[docs/coding-plans.md](./docs/coding-plans.md)** | **14 家第三方 Coding Plan 详表 + 避坑警示区** | 查具体档位价格、5h/周/月上限、杠杆率、暗倍率预警与黑箱平台避坑 |
| **[docs/models-matrix.md](./docs/models-matrix.md)** | **主流 5 家全量模型价目与热门模型横向对照** | 一页对比 OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / OpenKodo 模型额度与倍率 |
| **[docs/ide-and-domestic.md](./docs/ide-and-domestic.md)** | **国际 IDE 编程工具 + 国内 Coding Plan + 免费额度速查** | 对比 AWS Kiro、Copilot、Grok Build、Z.ai GLM、通义灵码、CodeBuddy、Trae 等 |
| **[docs/deals-and-risks.md](./docs/deals-and-risks.md)** | **活动时间线 · 选型矩阵 · 话术避坑 · 待核清单 · 历史缩水记录** | 盯紧截止日期、年付前查平台缩水黑历史、识别虚假黑五话术 |
| **[openkodo-models.md](./openkodo-models.md)** | **附录：OpenKodo 全量模型价目与暗倍率对照表** | 查 OpenKodo 逐模型基准价、`credit_multiplier` 暗倍率与有效单价 |
| **[changelog.md](./changelog.md)** | **订阅制专题变更记录** | 只看每轮复核真实发生了哪些价格、额度或目录变动 |

---

## 🔄 维护与口径说明

- **聚焦范围**：本仓库仅维护**高性价比订阅制 Coding Plan、AI 编程工具订阅及配套活动/避坑**，不收录纯按量 API 中转、GPU 算力云或大厂通用消费级订阅。
- **严谨口径**：严格区分「官方确认」与「待核 / 第三方宣传」；遇到页面 JS 空壳（如 OpenKodo、Charm Hyper）以官方公开接口与前端源码为准；历史缩水记录独立留档，年付前务必先查。
- **上游来源**：核心数据提取自 [jundestiny-bit/ai_event](https://github.com/jundestiny-bit/ai_event) 并于 `2026-12-07` 完成官方接口与官网实时复核，外部评分参考 [AIPlanHub](https://github.com/HsMirage/AIPlanHub)。
