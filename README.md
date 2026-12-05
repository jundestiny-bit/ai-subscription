<div align="center">

# ⚡ ai-subscription — 高性价比 AI 订阅制精选榜

**专注追踪高性价比第三方 Coding Plan、AI 编程工具订阅、6 维度客观评分与避坑红黑榜**

[![Last Reviewed](https://img.shields.io/badge/重点复核-2026--12--06-2563eb?style=for-the-badge)](./changelog.md#2026-12-06-复核)
[![Synced](https://img.shields.io/badge/专题同步-2026--12--05-6366f1?style=for-the-badge)](./changelog.md)
[![Focus](https://img.shields.io/badge/聚焦方向-Coding%20Plan%20%2F%20订阅制-10b981?style=for-the-badge)](#-红黑榜与自研评分体系)
[![Avoid Pitfalls](https://img.shields.io/badge/避坑专栏-缩水与暗倍率预警-dc2626?style=for-the-badge)](./docs/coding-plans.md#三-避坑--缩水--低性价比警示专区)

[💎 13 家套餐详表](./docs/coding-plans.md) · [📊 5 家全量模型对照](./docs/models-matrix.md) · [💻 IDE 与国内方案](./docs/ide-and-domestic.md) · [🛡️ 活动与避坑](./docs/deals-and-risks.md) · [📋 OpenKodo 价目](./openkodo-models.md) · [📝 变更记录](./changelog.md)

</div>

> [!IMPORTANT]
> **2026-12-06 重点复核**（[变更记录](./changelog.md#2026-12-06-复核)）
> - **OpenKodo**：[官网](https://openkodo.dev/pricing) 当前 Pro 为 20 Key（旧 6），Max 标记即将推出（$99/月，100 并发、$1,250 池）；Go 页面仅显示 11 款，Haiku 5.5 标即将推出但 Billing 称已包含，实际权限待测。官网目录仍为 40 款（16 chat + 24 video）；公开接口与实扣本轮未重新验证，保留 12/05 快照，不再断言无单模型限制。
> - **OpenDesign**：[定价页](https://open-design.ai/pricing/) 展示新月订首月 8 折、年付卡面 7 折；Motion Week 对 DS Flash 1017 全日谷价一周，Go/Plus/Pro/Max 每周等效 $60/$80/$180/$300（非额外赠金，具体起止待核）。
> - **CodingPass**：[定价页](https://codingpass.ai/pricing) 为 Go/Plus/Pro 12/19/24 款，早鸟 12/25 截止；DeepAI 年付为 75 折（省 25%），并非 8 折。
> - **OpenCode Go / Atlas Cloud**：官网仍列 31 / 17 款；核心价格未变。其余平台及评分沿用原复核日期。
 
> [!NOTE]
> **2026-12-05 核心速报（历史快照）**（详情见 [changelog.md](./changelog.md#2026-12-05-复核)）
> - ⚫ **黑五窗口收官**：**OpenDesign** 黑五（`12/05 00:00` 北京）已结束（官网 `blackFridayEnd=""` 已清空）；**DeepAI** `BLACKFRIDAY` 已于 `12/04 07:59` 到期。
> - 🔬 **OpenKodo `12/05` 真实倍率实测**：修复「阴阳账单」（`Used == 实扣` `1.00×`），但后台仍执行分组暗倍率——**GPT-6.2/6.1 实测 `3.28×–3.33×`**（真实 `$3.70/$18.50`·`$0.93/$4.63`，约 4.6 折）、**`Flash Eco` 实测 `2.38×`**（仍比 `1017` 贵 4 倍）、`GLM-5.3-FlashX` **`1.23×`**、`MiniMax-M4` **`~0.92×`**；Go 档仍锁死 Claude。⚠️ **近期调整频繁，维持画中线暂不评分**。
> - 🆕 **OpenCode Go & AWS Kiro**：**OpenCode Go** 实采 `31` 款（免费模型限客户端）；**AWS Kiro** 永久免费 `50 credits/月` + 首升 Pro 赠 `500 trial credits`。
> - 🟢 **12 月仍活跃窗口**：**CodingPass** 早鸟（`12/25`，Plus `$30→$40`）· **Copilot Fusion** 30% off（`12/31`）· **Z.ai GLM** 季付 8 折 / 年付 7 折（常年确认）。
> - 🔁 **12/05 全网增量同步**：**OpenKodo** `38→40` 款（回归 `claude-haiku-5-5`、新增 `gpt-6-luna`/`HappyHorse 1.1`/`MiniMax-H3`）· **OpenCode Go** 实采 `31` 款（新增 `GLM-5.4`/`MiniMax M4`，`Kimi K3.1 Pro` 额度上调）· **CodingPass** `27→24` 款（移除 3 款 Gemini，`DS 1017` Plus 额度翻倍）· **Atlas Cloud** `qwen3.8-max` 涨价 · **OpenDesign** 旗舰池 `18→22` 款 · **DeepAI** 黑五码下线。

<details>
<summary><b>🔎 展开查看：12/03 接口核验技术细节 &amp; 已截止归档（OpenKodo / OpenCode / 已过期窗口）</b></summary>

- **OpenKodo（`12/03 00:13Z` &amp; `03:05Z` 双轮复核）**：`00:13Z` 接口快照曾为 36 款（18 聊天 + 18 视频）；`ai_event` 于 `02:44:52–02:44:54 UTC` 与 `03:05:06 UTC` 读取接口为 **32 款**（14 chat + 18 video），官网 `/models` 为 **36 行**（官网有而 API 暂缺：`glm-5.2`、`MiniMax-M2.7`、`MiniMax-M2.7-highspeed`、`MiniMax-M3`，仅记录差异不推断下线）。`Max $99/月`（1,250 credits）仅官网列出、API `plans` 未返回；前端 JS（`index-DucM56XJ.js`）可见 `Math.round(cost × credit_multiplier)` 公式，钱包超额是否套倍率 🔍 待核。
- **OpenCode Go（`12/03 03:05:04Z` 复核）**：当前 29 款，仅用 `Gemini 4 Argon` 时 Go/Go Plus 月上限 `$15/$60`、5h 估算 `142/566`；`Beam` 标 `Contributor New`，`Iceman` 标 `Contributor Free`；免费模型仅限 OpenCode 客户端使用。
- **OpenDesign Go 窗口补充**：官方计费页明确 Go 同时有 `5h` 与 `7d` 窗口（Flash 1017 最高 `$10/5h`、`$30/7d`；Flash Eco 最高 `$18/5h`、`$55/7d`），站内与 API 共用额度。
- **已截止归档（勿再按促销价预算）**：OpenCode Gemini 4 Argon 50% off（11/30 结束 / 官方未见）；Swarms Cloud（`12/02 PT`）；AppSumo（北京 `12/02 02:00`）。

</details>

---

### 🏆 13 家 Coding Plan 6 维度评分 & 价格象限

![13 家 Coding Plan 6 维度评分与价格象限](./assets/coding-plan-scores.svg)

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
| 🥈 **A 级** | [**OpenDesign**](./docs/coding-plans.md#21-opendesignopen-designai设计-agent--编码混合-5) | **87 / 4.4★**<br/><sub>(外部 5★)</sub> | `Powerformer, Inc.`<br/><sub>上海 VC 背书</sub> | Go `$10/月`（年付 `$7/月`） | `22×` 杠杆最高 + 不限人数 + **上海 VC/实体背书**；扣分：年付次年原价矛盾 |
| 🥈 **A 级** | [**Synthetic**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家) | **83 / 4.2★** | 实体未披露（JS）<br/><sub>海外独立团队</sub> | Go `$9/月` / Standard `$30/月` | 周再生额度 + 5× 并发 + **ZDR 零留存**；无闭源旗舰 |
| 🥈 **A 级** | [**Atlas Cloud**](./docs/coding-plans.md#26-atlas-cloud-coding-planatlascloudai机制最像主打四家的竞品) | **82 / 4.1★** | `Atlas Cloud AI Inc.`<br/><sub>华人出海/纽约实体</sub> | Lite `$20/月` | **全站唯一公开全部 token 倍率表**、20+ 客户端；仅 17 款纯开源 |
| 🥈 **A 级** | [**Kilo Pass**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家) | **82 / 4.1★** | `Kilo Code Inc.`<br/><sub>海外商业实体</sub> | Starter `$19/月` | **无速率限制** + 最高 40–50% 续订加赠 + 500+ 模型；充值收 5% 手续费 |
| 🥈 **A 级** | [**NanoGPT Pro**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家) | **81 / 4.1★** | `NanoGPT LLC`<br/><sub>海外商业实体</sub> | Pro `$12/月` | **60M/周**开源超大输入池 + 100 图/天；闭源旗舰走 PAYG |
| 🥉 **B 级** | [**CodingPass**](./docs/coding-plans.md#24-codingpasscodingpassaiclaude-旗舰中心) | **75 / 3.8★** | 未公开实体<br/><sub>海外第三方转售</sub> | Plus 早鸟 `$30/月` | 含 **部分 Gemini 4 / Grok 4.7 / Kimi K3**；并发仅 `2–4` 路、实体未公开、12/26 涨价 |
| 🥉 **B 级** | [**Chutes.ai**](./docs/coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家) | **75 / 3.8★** | `Chutes Global Corp.`<br/><sub>海外商业实体</sub> | Plus `$10/月` / Pro `$20/月` | **TEE 硬件级隐私**开源推理 + 超额 6%–10% 折扣；日配额透明度待核 |
| 🥉 **B 级** | [**CommandCode**](./docs/coding-plans.md#25-commandcodecommandcodeai激进低价--充值结转-35) | **72 / 3.6★**<br/><sub>(外部 3.5★)</sub> | `Langbase, Inc.`<br/><sub>海外创业公司</sub> | GO `$1` / GOAT `$10` / Pro `$20` | 充值永不过期 + 解锁旗舰；下午延迟 10–40s、账单异常反馈 |
| 🟡 **C 级** | [**FreeBuff**](./docs/coding-plans.md#27-freebufffreebuffcom广告补贴型按小时计量) | **68 / 3.4★** | `Freebuff, Inc.`<br/><sub>海外 YC 团队</sub> | Free `$0` | **30 小时/天**慷慨免费层；⚠️ **广告补贴 ZDR 极高风险严禁传敏感代码** |
| 🟡 **C 级** | [**DeepAI**](./docs/coding-plans.md#32-deepaideepaicom通用全家桶编程非核心) | **64 / 3.2★** | `Deep AI, Inc.`<br/><sub>海外老牌实体</sub> | Pro `$9.99/月` | 仅适合免费/Pro 轻度碰旗舰；高档位编程额度不涨且不退款 |
| ⚠️ **避坑** | [**Charm Hyper**](./docs/coding-plans.md#31-charm-hyperhypercharmland-1改版同价缩水-7-倍) | **37 / 1.9★**<br/><sub>(外部 1★)</sub> | `Charmbracelet, Inc.`<br/><sub>海外开源厂商</sub> | Shred Diet `$10/周` | **10.16 改版缩水约 7 倍**、JS 空壳、Shred 存续性存疑 |
| ⏸️ **观察** | [**OpenKodo**](./docs/coding-plans.md#23-openkodoopenkododev无单模型上限共享池含暗倍率) | ~~89 / 4.5★~~<br/><sub>(暂不参与评分)</sub> | 未公开注册实体<br/><sub>疑似华人团队（`@yunna11` 认领）</sub> | Go `$9.9` / Pro `$19.9` / Max `$99`（未开放） | ⚠️ **近期调整极其频繁、实体未公开且存在暗倍率，暂画中线不参与评分，请在官网核实** |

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
        OD["🥈 OpenDesign Go · 4.4★<br/>$10→$220 · 上海VC实体/不限人数"]
        SYN["🥈 Synthetic / Chutes · 4.2★/3.8★<br/>$9周再生5×并发 / $10 TEE隐私"]
        NANO["🥈 NanoGPT Pro · 4.1★<br/>$12/月 · 60M/周开源大流量"]
        OK["⏸️ OpenKodo Go · 暂不评分<br/>$8.25/月 · 频繁调整请核实官网"]
        CC["🥉 CommandCode · 3.6★<br/>GO $1试水 · GOAT $10结转"]
    end

    subgraph Tier20 ["🔥 $19–$30 档 · 旗舰与生态"]
        direction TB
        AC["🥈 Atlas Cloud Lite · 4.1★<br/>$20 · 纽约实体/倍率全公开"]
        KILO["🥈 Kilo Pass Starter · 4.1★<br/>$19 · 无速限+最高50%续订加赠"]
        ZAI["🥈 Z.ai GLM Plan<br/>年付7折 · GLM-5.4 1.5×额度"]
        CP["🥉 CodingPass Plus · 3.8★<br/>$30早鸟 · Gemini4/Grok4.7补全"]
        OKPRO["⏸️ OpenKodo Pro · 暂不评分<br/>$19.9→$250 · 频繁调整请核实官网"]
    end

    Low -->|"透明矩阵 + 明确美国实体"| OC
    Low -->|"最高杠杆 + 团队共享"| OD
    Low -->|"ZDR隐私 / TEE硬件隔离"| SYN
    Low -->|"60M/周开源大流量"| NANO
    Low -->|"GPT/开源模型 · 权限待核"| OK
    Low -->|"$1试水 + 充值永不过期"| CC

    Mid -->|"精算倍率 + 20+客户端"| AC
    Mid -->|"无速限 + 500+模型加赠"| KILO
    Mid -->|"GLM-5.4 / 国内生态"| ZAI
    Mid -->|"要Gemini4/Grok/目录稳定"| CP
    Mid -->|"Claude/GPT + 40并发（实扣待复测）"| OKPRO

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
    class OD,OC gold;
    class OK,OKPRO,SYN,NANO,ZAI,CP,AC silver;
    class CC,KILO bronze;
    class IDE ide;
```

---

## 📂 仓库文档导航

| 文档 | 内容说明 | 适合场景 |
| :--- | :--- | :--- |
| **[docs/coding-plans.md](./docs/coding-plans.md)** | **13 家第三方 Coding Plan 详表 + 避坑警示区** | 查具体档位价格、5h/周/月上限、杠杆率、暗倍率预警与黑箱平台避坑 |
| **[docs/models-matrix.md](./docs/models-matrix.md)** | **主流 5 家全量模型价目与热门模型横向对照** | 一页对比 OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / OpenKodo 模型额度与倍率 |
| **[docs/ide-and-domestic.md](./docs/ide-and-domestic.md)** | **国际 IDE 编程工具 + 国内 Coding Plan + 免费额度速查** | 对比 AWS Kiro、Copilot、Grok Build、Z.ai GLM、通义灵码、CodeBuddy、Trae 等 |
| **[docs/deals-and-risks.md](./docs/deals-and-risks.md)** | **活动时间线 · 选型矩阵 · 话术避坑 · 待核清单 · 历史缩水记录** | 盯紧截止日期、年付前查平台缩水黑历史、识别虚假黑五话术 |
| **[openkodo-models.md](./openkodo-models.md)** | **附录：OpenKodo 全量模型价目与暗倍率对照表** | 查 OpenKodo 逐模型基准价、`credit_multiplier` 暗倍率与有效单价 |
| **[changelog.md](./changelog.md)** | **订阅制专题变更记录** | 只看每轮复核真实发生了哪些价格、额度或目录变动 |

---

## 🔄 维护与口径说明

- **聚焦范围**：本仓库仅维护**高性价比订阅制 Coding Plan、AI 编程工具订阅及配套活动/避坑**，不收录纯按量 API 中转、GPU 算力云或大厂通用消费级订阅。
- **严谨口径**：严格区分「官方确认」与「待核 / 第三方宣传」；遇到页面 JS 空壳（如 OpenKodo、Charm Hyper）以官方公开接口与前端源码为准；历史缩水记录独立留档，年付前务必先查。
- **上游来源**：核心数据提取自 [jundestiny-bit/ai_event](https://github.com/jundestiny-bit/ai_event) 并于 `2026-12-03` 完成官方接口与官网实时复核，外部评分参考 [AIPlanHub](https://github.com/HsMirage/AIPlanHub)。
