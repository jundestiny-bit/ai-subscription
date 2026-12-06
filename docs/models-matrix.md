# 📊 主流 Coding Plan 全量模型价目与额度对照表

![Snapshot](https://img.shields.io/badge/数据复核-2026--12--07-blue?style=flat-square)
![Coverage](https://img.shields.io/badge/对照平台-5%20大主流-10b981?style=flat-square)

> **快速跳转**：[↩ 返回首页](../README.md) · [💎 套餐详表](./coding-plans.md) · [🔥 热门模型跨平台横向对照](#-热门模型跨-5-家平台横向对照表) · [1. OpenCode Go (31款)](#1-opencode-go31-款实采目录全量额度矩阵) · [2. CodingPass (24款)](#2-codingpass24-款全量额度与-5h-上限表) · [3. Atlas Cloud (17款)](#3-atlas-cloud17-款纯开源全量-token-倍率表) · [4. OpenDesign (14 Coding + 22 旗舰)](#4-opendesign14-款-coding--22-款旗舰分档额度表) · [5. OpenKodo (40款 · 🚫 不推荐)](../openkodo-models.md)

> [!NOTE]
> 本页以 **2026-12-07** 实时复核为基准：OpenCode Go（`31` 款）、CodingPass（`24` 款）、Atlas Cloud（`17` 款）与 OpenDesign（`14+22` 款）`12/07` 官网复核无变动；OpenKodo 已于 **`12/07 01:13` 重拉接口并完成实测（`40` 款 · `allowances_enforced: true` 硬限额回滚，🚫 明确不推荐购买）**，详见 [openkodo-models.md](../openkodo-models.md)。

---

## 🔥 热门模型跨 5 家平台横向对照表

> 以各平台 **$10–$30 入门/主力档** 为基准，对比同一模型在不同订阅中的真实可用额度或计费倍率：

| 热门模型 | OpenDesign<br/>(Go `$10` / Plus `$20`) | OpenCode Go<br/>(Go `$10` / Plus `$40`) | OpenKodo（🚫 **不推荐购买**）<br/>(Go `$9.9` / Pro `$19.9` · 硬限额) | CodingPass<br/>(Go `$10` / Plus `$30`早鸟) | Atlas Cloud<br/>(倍率 In/Out) | 横向结论 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DeepSeek V4.1 Flash** | 主力档 `$120` / `$160`（Eco `$220` / `$290`） | `$100` / `$200`（5h: `43.3K` / `86.7K`） | Go `$100` / Pro `$250`：`Eco` 涨回 `0.30/1.20`，谷时 `0.47×`(`$0.14/$0.56`) | `$40` / `$125`（5h: `2,260` / `17,700`） | `0.500 / 1.980`（省 50%） | **OpenDesign**（杠杆最高）· **OpenCode Go** · CodingPass Plus 额度翻倍 |
| **DeepSeek V4 Pro** | 次档 `$60` / `$80` | `$15` / `$60`（5h: `1,040` / `4,180`） | 硬上限：Go `$70` / Pro `$175`（参考 `~1.43×`） | ❌ 未收录 | `2.180 / 6.530`（省 50%） | **OpenDesign / OpenCode Go** |
| **GLM-5.3** | ❌ 未收录（仅 Flash） | **`$200` / `$400`**（5h: `2,640` / `5,280`） | 硬上限：Go `$100` / Pro `$250` | ❌ 未收录 | ❌ 仅至 GLM-5.2 | **OpenCode Go**（`$200` 池极稳） |
| **GLM-5.3-Flash** | 次档 `$60` / `$80` | `$60` / `$180`（5h: `6,320` / `18,900`） | 硬上限：Go `$70` / Pro `$175`（实测 **`1.31×`**） | `$40` / `$125`（5h: `1,690` / `5,270`） | `0.400 / 3.960`（省 20%） | **OpenCode Go / OpenDesign** |
| **Kimi K2.7 Code** | 次档 `$60` / `$80` | ❌ 12/03 已移除 | ❌ 12/01 已下架 | `$40` / `$125`（5h: `262` / `819`） | `1.720 / 7.260`（省 45%） | **OpenDesign / Atlas Cloud** |
| **Kimi K3.1 Pro** | 旗舰池（Plus `$20` 起） | `$60` / `$120`（5h: `588` / `1,180`） | ❌ 12/01 已下架 | Plus `$125` / Pro `$300`（5h: `585` / `1,400`） | ❌ 未收录 | 轻度选 **OpenCode Go**，重度选 **CodingPass** |
| **Claude Opus 5.5** | 旗舰池（Plus `$20` / Pro `$120`） | ❌ 未收录 | 🚫 Go `402`；**Pro 上限暴砍 `-88%`（仅 `$25`）** | Plus `$200`（5h: `570` · Go 锁死不可用 · 4并发） | ❌ 未收录 | **CodingPass Plus（`$200` 池）**；OpenKodo Pro 仅 `$25` 远不如前者 |
| **Claude Sonnet 5.5** | 旗舰池（Plus `$20` / Pro `$120`） | ❌ 未收录 | 🚫 Go `402`；**Pro 上限暴砍 `-88%`（仅 `$25`）** | Go `$60` / Plus `$200`（5h: `342` / `1,140`） | ❌ 未收录 | **CodingPass**（Go `$60`/Plus `$200`）；OpenKodo 仅 `$25` |
| **Claude Haiku 5.5** | 小档 `$15` / `$20`（Go 可用） | `$15` / `$60`（5h: `3,850` / `15,400`） | ⚠️ `12/07` 回架即带 **`4.69×` 暗倍率**（`$0.47/$2.34`）；Go `$20`/Pro `$50` | Go `$60` / Plus `$200`（5h: `5,180` / `17,300`） | ❌ 未收录 | **CodingPass**（`$60` 池）· **OpenDesign Go** · **OpenCode Go** |
| **GPT-6.2 Sol / Astra** | 旗舰池含 `GPT-6.2 Astra / Sol` | ❌ 仅 `GPT-6 Luna` | 🚫 **Go 已被踢出（`402`）**；恢复 `7.2×` 原价；Pro `Astra` 仅 `$25`/`Sol` `$50` | Sol Plus `$200` · Astra Pro `$500` | ❌ 未收录 | **OpenDesign / CodingPass**（OpenKodo Go 已不可用、Pro 暴砍） |

---

## 1. OpenCode Go（31 款实采目录）全量额度矩阵

> 数据源：`https://opencode.ai/console/go`（2026-12-05 实采，已移除 `GLM-5.2` 与 `Kimi K2.7 Code`；新增 `GLM-5.4` 与 `MiniMax M4`）。Go `$10/月`（总池 `$60`）、Go Plus `$40/月`；**5h = 月 20%、周 = 月 50%**；免费模型仅限 OpenCode 客户端。

| # | 模型 | Go 5h 估算请求 | Go Plus 5h 估算请求 | Go 月上限 | Go Plus 月上限 | 备注 |
| :---: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `Kimi K3` | 98 | 392 | $15 | $60 | — |
| 2 | `Kimi K3.1 Pro` | 588 | 1,180 | $60 | $120 | 12/05 月额度由 $15/$60 上调 |
| 3 | `GLM-5.4` | 198 | 792 | $15 | $60 | 🆕 New |
| 4 | `Qwen3.8 Max` | 162 | 647 | $15 | $60 | — |
| 5 | `Grok 4.7` | 169 | 676 | $15 | $60 | — |
| 6 | `Step 5` | 426 | 1,700 | $15 | $60 | New |
| 7 | `Qwen4 Max` | 463 | 1,850 | $15 | $60 | — |
| 8 | `Gemini 4 Argon` | 142 | 566 | $15 | $60 | 12/03 上限由 $30/$120 下调 |
| 9 | `DeepSeek V4 Pro` | 1,040 | 4,180 | $15 | $60 | — |
| 10 | `Hy4 preview` | 1,350 | 5,410 | $30 | $120 | — |
| 11 | `GPT-5.6 Luna` | 2,050 | 8,200 | $15 | $60 | — |
| 12 | `GLM-5.3` | 2,640 | 5,280 | **$200** | **$400** | 高额度主力 |
| 13 | `Hy4` | 2,710 | 10,800 | $60 | $240 | — |
| 14 | `MiniMax-M3` | 3,210 | 9,620 | $60 | $180 | — |
| 15 | `MiMo-V2.6-Pro` | 3,260 | 13,000 | $15 | $60 | — |
| 16 | `Claude Haiku 5.5` | 3,850 | 15,400 | $15 | $60 | — |
| 17 | `MiniMax M3.1 Flash` | 3,880 | 15,500 | $20 | $80 | — |
| 18 | `GPT-6 Luna` | 4,230 | 16,900 | $15 | $60 | — |
| 19 | `Hy3` | 4,300 | 17,200 | $60 | $240 | — |
| 20 | `Qwen3.7 Plus` | 4,310 | 12,900 | $60 | $180 | — |
| 21 | `Qwen3.8 Flash` | 5,400 | 16,200 | $30 | $90 | — |
| 22 | `GLM-5.3-Flash` | 6,320 | 18,900 | $60 | $180 | — |
| 23 | `LongCat-2.5` | 11,400 | 45,700 | $60 | $240 | — |
| 24 | `MiMo-V2.6-Flash` | 30,100 | 60,200 | $60 | $120 | — |
| 25 | `DeepSeek V4.1 Flash 1017` | 43,300 | 86,700 | $100 | $200 | — |
| 26 | `MiniMax M4` | 790 | 3,160 | $15 | $60 | 🆕 New |
| 27 | `Muse Spark 1.2` | 45,300 | 90,600 | $60 | $120 | Contributor · 限区 |
| 28 | `Muse Spark 1.3` | 45,300 | 90,600 | $60 | $120 | Contributor · 限区 |
| 29 | `Hy4 flash` | 60,700 | 121,000 | $100 | $200 | New（当前表内已转付费） |
| 30 | `Beam` | ∞ | ∞ | ∞ | ∞ | Contributor New · 限区 · 限时 |
| 31 | `Iceman` | ∞ | ∞ | ∞ | ∞ | **Free** · Contributor · 限时 |

---

## 2. CodingPass（24 款全量）额度与 5h 上限表

> 数据源：`https://codingpass.ai/models`（2026-12-05 实采页面模型 JSON）。早鸟价 **12/25 截止**（Go `$10`、Plus `$30`、Pro `$100`）；所有模型共用月度美元额度池，叠加 5h 请求上限。

| # | 模型 | 模型 ID | 分组 | Go 月额度 (5h) | Plus 月额度 (5h) | Pro 月额度 (5h) |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | `Claude Sonnet 5.5` | `claude-sonnet-5-5` | 旗舰 | `$60` (342) | `$200` (1,140) | `$500` (2,850) |
| 2 | `Claude Opus 5.5` | `claude-opus-5-5` | 旗舰 | — | **`$200`** (570) | `$500` (1,420) |
| 3 | `Claude Fable 5.2` | `claude-fable-5-2` | 旗舰 | — | — | **`$500`** (848) |
| 4 | `GPT-6.2 Sol` | `gpt-6.2-sol` | 旗舰 | — | `$200` (1,140) | `$500` (2,850) |
| 5 | `GPT-6.2 Astra` | `gpt-6.2-astra` | 旗舰 | — | — | `$500` (712) |
| 6 | `Claude Haiku 5.5` | `claude-haiku-5-5` | 前沿 | `$60` (5,180) | `$200` (17,300) | `$500` (43,200) |
| 7 | `Claude Fable 5.1` | `claude-fable-5-1` | 前沿 | — | — | `$500` (678) |
| 8 | `GPT-6 Luna` | `gpt-6-luna` | 前沿 | `$60` (5,180) | `$200` (17,300) | `$500` (43,200) |
| 9 | `GPT-6.1 Terra` | `gpt-6.1-terra` | 前沿 | `$60` (684) | `$200` (2,280) | `$500` (5,700) |
| 10 | `GPT-6.1 Sol` | `gpt-6.1-sol` | 前沿 | — | `$200` (1,140) | `$500` (2,850) |
| 11 | `GPT-6 Astra` | `gpt-6-astra` | 前沿 | — | — | `$500` (432) |
| 12 | `Grok 4.7` | `grok-4.7` | 前沿 | — | `$200` (540) | `$500` (1,350) |
| 13 | `Gemini 4 Hydrogen` | `gemini-4-hydrogen` | 前沿 | `$60` (508) | `$200` (1,690) | `$500` (4,230) |
| 14 | `Gemini 4 Neon` | `gemini-4-neon` | 前沿 | — | `$200` (846) | `$500` (2,110) |
| 15 | `Hy4` | `hy4` | 前沿 | `$40` (657) | `$125` (2,050) | `$300` (4,930) |
| 16 | `DeepSeek V4.1 Flash 1017` | `deepseek-v4.1-flash` | 开源 | `$40` (2,260) | `$125` (**17,700**) | `$300` (42,400) |
| 17 | `Kimi K2.7 Code` | `kimi-k2.7-code` | 开源 | `$40` (262) | `$125` (819) | `$300` (1,970) |
| 18 | `Kimi K3.1 Pro` | `kimi-k3.1-pro` | 开源 | — | `$125` (585) | `$300` (1,400) |
| 19 | `Kimi K3` | `kimi-k3` | 开源 | — | `$125` (390) | `$300` (936) |
| 20 | `GLM-5.3-Flash` | `glm-5.3-flash` | 开源 | `$40` (1,690) | `$125` (5,270) | `$300` (12,700) |
| 21 | `GLM-5.3-FlashX` | `glm-5.3-flashx` | 开源 | `$40` (649) | `$125` (2,030) | `$300` (4,870) |
| 22 | `Qwen3.8 Flash` | `qwen3.8-flash` | 开源 | `$40` (2,280) | `$125` (7,120) | `$300` (17,100) |
| 23 | `MiniMax-M3` | `minimax-m3` | 开源 | `$40` (833) | `$125` (2,600) | `$300` (6,250) |
| 24 | `MiMo-V2.6-Flash` | `mimo-v2.6-flash` | 开源 | `$40` (5,390) | `$125` (16,800) | `$300` (40,400) |

> **12/05 下架（`27 → 24` 款）**：`Gemini 3.8 Flash` / `Gemini 4 Argon` / `Gemini 4 Carbon` 已从 `codingpass.ai/models` 移除；`DeepSeek V4.1 Flash 1017` Plus 月额度翻倍（`7,060 → 17,700`）。

---

## 3. Atlas Cloud（17 款纯开源）全量 Token 倍率表

> 数据源：`https://www.atlascloud.ai/coding-plan`（2026-12-05 实采）。计量：points（输入 token × 输入倍率 + 输出 × 输出倍率 + 缓存读写），Starter `$10` = `16.5M/周`、Lite `$20` = `33M/周`。**12/05 调价**：`qwen/qwen3.8-max` 由 `1.19/5.94` 调为 `3.96/11.88`（省 40% 不变）。

| # | 模型 ID | 输入倍率 | 输出倍率 | Cache 写倍率 | Cache 读倍率 | 相对官方刊例省 |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: |
| 1 | `deepseek-ai/deepseek-v4.1-flash` | 0.500 | 1.980 | — | 0.050 | 50% |
| 2 | `zai-org/glm-5.3-flash` | 0.400 | 3.960 | — | 0.080 | 20% |
| 3 | `deepseek-ai/deepseek-v4-pro-0813` | 2.180 | 6.530 | — | 0.220 | 50% |
| 4 | `deepseek-ai/deepseek-v4-flash-0731` | 0.730 | 2.180 | — | 0.070 | 50% |
| 5 | `qwen/qwen3.8-max` | 3.960 | 11.880 | 4.950 | 0.500 | 40% |
| 6 | `bytedance/doubao-seed-2.1-turbo-260628` | 1.190 | 5.940 | — | 0.238 | 20% |
| 7 | `bytedance/doubao-seed-2.1-pro-260628` | 2.380 | 11.880 | — | 0.475 | 20% |
| 8 | `zai-org/glm-5.2` | 3.700 | 11.620 | — | 0.686 | 20% |
| 9 | `moonshotai/kimi-k2.7-code` | 1.720 | 7.260 | — | 0.345 | 45% |
| 10 | `deepseek-ai/deepseek-v4-pro` | 2.870 | 5.750 | — | 0.231 | 50% |
| 11 | `deepseek-ai/deepseek-v4-flash` | 0.730 | 2.180 | — | 0.070 | 50% |
| 12 | `moonshotai/kimi-k2.6` | 1.720 | 7.260 | — | 0.290 | 45% |
| 13 | `qwen/qwen3.6-plus` | 3.300 | 9.900 | 0.660 | 1.980 | 50% |
| 14 | `zai-org/glm-5.1` | 2.540 | 7.990 | — | 0.472 | 45% |
| 15 | `zai-org/glm-5` | 1.820 | 5.810 | — | 0.363 | 45% |
| 16 | `moonshotai/kimi-k2.5` | 1.090 | 5.450 | — | 0.182 | 45% |
| 17 | `deepseek-ai/deepseek-v3.2` | 0.420 | 0.620 | — | 0.193 | 55% |

---

## 4. OpenDesign（14 款 Coding + 22 款旗舰）分档额度表

> 数据源：`https://open-design.ai/pricing`（2026-12-06 官网复核）。Go `$10`（纯 Coding）、Plus `$20`（Coding `$290` + 旗舰 `$20`）、Pro `$100`（Coding `$660` + 旗舰 `$120`）、Max `$200`（Coding `$1,110` + 旗舰 `$300`）。

### 4.1 Coding Plan（14 款，另有 1 条限时活动行）

| 档级 | 模型名称 | 四档额度（Go / Plus / Pro / Max） |
| :--- | :--- | :--- |
| **Eco** | `DeepSeek V4.1 Flash Eco` | `$220 / $290 / $660 / $1,110` |
| **主力** | `DeepSeek V4.1 Flash` | `$120 / $160 / $360 / $600`（常规 Go 145,600 次 / 7 天） |
| **次档** | `DeepSeek V4 Pro` · `Kimi K2.7 Code` · `GLM-5.3 Flash` · `MiniMax M3.1 Flash` · `Hy4 Preview` · `DeepSeek V4 Flash` · `DeepSeek V4 Flash Vision Exp` | `$60 / $80 / $180 / $300` |
| **小档** | `MiMo V2.6 Pro` · `MiMo V2.6 Flash` · `Claude Haiku 5.5` · `GPT-6 Luna` | `$15 / $20 / $45 / $75` |
| **新增** | `MiniMax M4` | `$60 / $80 / $180 / $300` |
| **限时活动** | `DeepSeek V4.1 Flash Off-peak promo`（全日谷价一周，起止待核） | 每周等效 `$60 / $80 / $180 / $300`，不另赠额度；Go 估算 291,200 次 / 7 天 |

### 4.2 旗舰池（22 款，Plus 起可用）

| 厂商系列 | 包含模型（Plus `$20` / Pro `$120` / Max `$300` 共享旗舰池） |
| :--- | :--- |
| **OpenAI** | `GPT-6 Astra` · `GPT-6 Sol` · `GPT-6.1 Terra` · `GPT-6.2 Astra` · `GPT-6.2 Sol` |
| **Anthropic** | `Claude Fable 5.2` · `Claude Fable 5.1` · `Claude Opus 5.5` · `Claude Sonnet 5.5` |
| **Google** | `Gemini 4 Neon` · `Gemini 4 Hydrogen` · `Gemini 4 Argon` · `Gemini 4 Carbon` · `Gemini 3.8 Flash` |
| **xAI / 国产旗舰** | `Grok 4.7` · `Kimi K3.1 Pro` · `Kimi K3` · `Muse Ember` · `Muse Spark 1.3` · `Muse Wonder` · `GLM-5.3 Flash-X` · `Hunyuan 4 Flash` |
