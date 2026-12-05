<div align="center">

# 📋 附录 A：OpenKodo 全量模型价目表

**基于 `openkodo.dev` 公开接口 `api/public/plans` 的全量模型定价、限额与倍率快照**

[![Snapshot](https://img.shields.io/badge/快照日期-2026--12--05-2563eb?style=flat-square)](./openkodo-models.md)
[![API Updated](https://img.shields.io/badge/接口更新-2026--12--04%2016%3A54Z-0891b2?style=flat-square)](https://api.openkodo.dev/api/public/plans)
[![Models](https://img.shields.io/badge/在售模型-40%20款-16a34a?style=flat-square)](#1-聊天模型16-款含-1205-实测倍率与真实单价对照)
[![Concurrency](https://img.shields.io/badge/并发配额-Go%2020%20%2F%20Pro%2040-7c3aed?style=flat-square)](#5-更新与巡检提示)

[🏠 仓库首页](./README.md) · [📊 5家全量模型对照](./docs/models-matrix.md) · [📝 变更记录](./changelog.md) · [↩️ 返回 OpenKodo 详表](./docs/coding-plans.md#23-openkodoopenkododev全模型订阅按官方刊例价扣额度)

---

**本页目录**：[1. 聊天模型（16）](#1-聊天模型16-款) · [2. 图像模型（0）](#2-图像模型0-款1201-已全部下架) · [3. 视频模型（24）](#3-视频模型24-款) · [4. 嵌入模型（0）](#4-嵌入模型0-款1201-已全部下架) · [5. 更新与巡检提示](#5-更新与巡检提示)

</div>

> [!CAUTION]
> **高频变动预警**：OpenKodo **近期调整极其频繁**（目录、套餐权限与暗倍率一日多变），**本表数据可能已滞后或不准，使用前请务必在官网 [`openkodo.dev/models`](https://openkodo.dev/models) 与 [`openkodo.dev/pricing`](https://openkodo.dev/pricing) 核实最新数据**！

> [!NOTE]
> **数据源与口径说明（12/05 接口及实测快照；12/06 官网补充）**
> - **数据来源**：[`https://api.openkodo.dev/api/public/plans`](https://api.openkodo.dev/api/public/plans)（12/05 历史公开接口；12/06 本轮接口无法读取，未刷新下列价格与实扣倍率）。
> - **计划级配额**：Go `$9.9/月`（`$99/年` · 月度池 `$100` · 5h `$25` / 70,000 次 · 周 `$50` · **并发 20** · 150 RPM · 3 Key）；Pro `$19.9/月`（`$199/年` · 月度池 `$250` · 5h `$50` / 140,000 次 · 周 `$100` · **并发 40** · 300 RPM · 20 Key（12/06 官网，旧值 6））；Max `$99/月`（月度池 `$1,250`，官网 Coming soon，20 Key/100 并发/5h $250/周 $500；Billing 文档列年付 $990）。12/03 曾宣称取消单模型上限；12/06 官网显示模型级额度，实际是否为硬上限待核。
> - **12/06 官网补充**：[Pricing](https://openkodo.dev/pricing) Go 列 11 款，Haiku 标 soon，而 [Billing](https://openkodo.dev/docs/billing) 称已包含；M4 月额度分别为 $15/$10，存在冲突。Go 的 GLM/混元 $70、DS Pro $80、DS Flash 1017/Eco $100、Luna/Haiku $20。目录页仍为 40 款。实际权限、模型级限额及实扣未重新验证。
> - **⚠️ 隐藏暗倍率与 `12/05` 实测（重要）**：公开接口虽已隐藏 `credit_multiplier` 字段，但 `12/05 09:48` 实测响应头 `X-OpenKodo-Credits-Used-Micros` 与 `Remaining-Micros` 扣减差额已一致（`1.00×`），且实测后端仍在执行暗倍率：`GPT-6.2/6.1` 为 **`3.28×–3.33×`**（较 `12/03` 的 `4.3×` 下调，折算后约常规价 4.6 折）、`DeepSeek V4.1 Flash Eco` 为 **`2.38×`**（仍比 `1017` 贵 4 倍）、`GLM-5.3-FlashX` 为 **`1.23×`**、`MiniMax-M4` 为 **`~0.92×`**、`GLM-5.3-Flash` 约 **`1.00×`**。
> - **峰谷价字段**：`12/05 09:48`（`01:48 UTC`）实测 `deepseek-v4.1-flash-1017`（`0.48×`）与 `hy4-flash`（`0.55×`）均触发了谷时半价；`claude-opus-5-5` 与 `claude-sonnet-5-5` 在 Go 档返回 `HTTP 403 model_not_in_plan`（限 `Pro / Max`）。
> - **长上下文**：GPT 3 款模型的 `high_rate_threshold_tokens` 为 `272,000`，超过阈值按 `high_*` 字段计价，下表展示基准价与实测有效价。
> - **目录构成（`2026-12-05` 快照）**：共计 **40 款** = `16` 聊天（回归 `claude-haiku-5-5`、新增 `gpt-6-luna` 与 `MiniMax-M4`，下架 `claude-fable-5-2`）+ `24` 视频（新增 `HappyHorse 1.1` ×3、`MiniMax-H3` ×3）。

---

## 1. 聊天模型（16 款，含 `12/05` 实测倍率与真实单价对照）

> **读法**：**真实扣费单价 = 接口标价 × 实测倍率**。注意 `deepseek-v4.1-flash-economy` 标价看似最低，但实测 `2.38×` 后真实单价为 **`$0.57 / $2.29`**，仍比 `1017` 贵约 4 倍！

| 模型 ID | 厂商 | 接口标价 ($/M) | `12/05` 实测倍率 | 真实扣费单价 ($/M) | 权限 / 状态 |
| :--- | :--- | ---: | :---: | ---: | :--- |
| `claude-haiku-5-5` | Anthropic | `0.1000 / 0.5000` | *(回归待测)* | *(待测)* | 🆕 回归；Go 权限待核（Pricing soon / Billing 已包含） |
| `gpt-6-luna` | GPT | `0.0139 / 0.0694` | *(待测)* | *(待测)* | 🆕 全档可用 |
| `MiniMax-M4` | MiniMax | `0.8000 / 3.1000` | **`~0.92×`** | **`~$0.74 / $2.85`** | 🆕 全档可用 |
| `claude-opus-5-5` | Anthropic | `4.0000 / 20.0000` | *(12/03 曾为 1.2×)* | *(约 `4.80 / 24.00`)* | 🔒 限 `Pro / Max`（Go 403） |
| `claude-sonnet-5-5` | Anthropic | `2.0000 / 10.0000` | *(12/03 曾为 1.2×)* | *(约 `2.40 / 12.00`)* | 🔒 限 `Pro / Max`（Go 403） |
| `deepseek-v4-pro-0813` | DeepSeek | `1.3200 / 3.9600` | *(控制台关闭待测)* | *(待测)* | 全档可用 |
| `deepseek-v4.1-flash-1017` | DeepSeek | `0.3000 / 1.2000` | **`0.48×`** *(谷时)* | **`$0.14 / $0.58`** *(谷时)* | 全档可用 |
| `deepseek-v4.1-flash-economy` | DeepSeek | `0.2400 / 0.9600` | **`2.38×`** | **`$0.57 / $2.29`** | ⚠️ 暗倍率比 `1017` 贵 4 倍 |
| `glm-5.3` | GLM | `1.4000 / 4.4000` | *(控制台关闭待测)* | *(待测)* | 全档可用 |
| `glm-5.3-flash` | GLM | `0.1500 / 0.5000` | **`~1.00×`** | **`~$0.15 / $0.50`** | 全档可用 |
| `glm-5.3-flashx` | GLM | `0.3944 / 1.3803` | **`1.23×`** | **`$0.49 / $1.70`** | 全档可用 |
| `gpt-6.1-terra` | GPT | `0.1389 / 0.6944` | **`3.28×`** | **`$0.46 / $2.28`** | ⬇️ 约常规 4.6 折 |
| `gpt-6.2-astra` | GPT | `1.1111 / 5.5556` | **`3.33×`** | **`$3.70 / $18.50`** | ⬇️ 约常规 4.6 折 |
| `gpt-6.2-sol` | GPT | `0.2778 / 1.3889` | **`3.33×`** | **`$0.93 / $4.63`** | ⬇️ 约常规 4.6 折 |
| `hy4` | Hunyuan | `0.8333 / 2.5000` | *(控制台关闭待测)* | *(待测)* | 全档可用 |
| `hy4-flash` | Hunyuan | `0.0694 / 0.2778` | **`0.55×`** *(谷时)* | **`~$0.04 / $0.15`** *(谷时)* | 全档可用 |

> **厂商分布（16 款聊天）**：DeepSeek `3` / GLM `3` / GPT `4` / Anthropic `3` / Hunyuan `2` / MiniMax `1`（回归 `claude-haiku-5-5`、新增 `gpt-6-luna`）。共享月池（Go `$100` / Pro `$250` / Max `$1,250`，Max 尚未开放）；12/06 模型级限制待核。

---

## 2. 图像模型（0 款，12/01 已全部下架）

> 原 `wan2.7-image`、`wan2.7-image-pro`、`qwen-image-3.0`、`qwen-image-3.0-pro`（4 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前图像模型在售数为 `0`。

---

## 3. 视频模型（24 款）

> 美元 / 秒（USD/s）；`分档` 为对应分辨率单价；`soundExtra` 为加音效附加费。

<details open>
<summary><b>🎬 展开 / 收起：24 款视频模型明细表（Vidu 10 · Kling 6 · Alibaba 2 · HappyHorse 3 · MiniMax-H3 3）</b></summary>

| 模型 ID | 厂商 | 基准 ($/s) | 分档 ($/s) |
| :--- | :--- | ---: | :--- |
| `wan3.0-video` | Alibaba | 0.090 | `1080P` 0.180 · `480P` 0.045 · `720P` 0.090 |
| `wan3.0-video-prime` | Alibaba | 0.135 | `1080P` 0.270 · `480P` 0.067 · `720P` 0.135 |
| `kling-3.0` | Kling | 0.090 | `1080P` 0.120 · `4K` 0.450 · `720P` 0.090 · `soundExtra` 0.045 |
| `kling-3.0-i2v` | Kling | 0.090 | `1080P` 0.120 · `4K` 0.450 · `720P` 0.090 · `soundExtra` 0.045 |
| `kling-3.0-motion-control` | Kling | 0.135 | `1080P` 0.180 · `720P` 0.135 |
| `kling-3.0-omni` | Kling | 0.090 | `1080P` 0.120 · `4K` 0.450 · `720P` 0.090 · `soundExtra` 0.045 |
| `kling-3.0-turbo` | Kling | 0.120 | `1080P` 0.150 · `720P` 0.120 |
| `kling-3.0-turbo-i2v` | Kling | 0.120 | `1080P` 0.150 · `720P` 0.120 |
| `viduq3` | Vidu | 0.034 | `1080P` 0.042 · `540P` 0.020 · `720P` 0.034 |
| `viduq3-mix` | Vidu | 0.067 | `1080P` 0.082 · `720P` 0.067 |
| `viduq3-pro` | Vidu | 0.056 | `1080P` 0.067 · `540P` 0.025 · `720P` 0.056 |
| `viduq3-pro-fast` | Vidu | 0.034 | `1080P` 0.042 · `720P` 0.034 |
| `viduq3-pro-i2v` | Vidu | 0.056 | `1080P` 0.067 · `540P` 0.025 · `720P` 0.056 |
| `viduq3-pro-start-end` | Vidu | 0.056 | `1080P` 0.067 · `540P` 0.025 · `720P` 0.056 |
| `viduq3-turbo` | Vidu | 0.034 | `1080P` 0.037 · `540P` 0.020 · `720P` 0.034 |
| `viduq3-turbo-i2v` | Vidu | 0.034 | `1080P` 0.037 · `540P` 0.020 · `720P` 0.034 |
| `viduq3-turbo-r2v` | Vidu | 0.028 | `1080P` 0.037 · `540P` 0.011 · `720P` 0.028 |
| `viduq3-turbo-start-end` | Vidu | 0.034 | `1080P` 0.037 · `540P` 0.020 · `720P` 0.034 |
| `happyhorse-1.1-t2v` | HappyHorse | 0.180 | `1080P` 0.720 · `720P` 0.180 |
| `happyhorse-1.1-i2v` | HappyHorse | 0.180 | `1080P` 0.720 · `720P` 0.180 |
| `happyhorse-1.1-r2v` | HappyHorse | 0.180 | `1080P` 0.720 · `720P` 0.180 |
| `MiniMax-H3` | MiniMax | 0.180 | `1080P` 0.720 · `720P` 0.180 |
| `MiniMax-H3-Highspeed` | MiniMax | 0.180 | `1080P` 0.720 · `720P` 0.180 |
| `MiniMax-H3-Max` | MiniMax | 0.180 | `1080P` 0.720 · `720P` 0.180 |

</details>

> **厂商分布**：Vidu `10` / Kling `6` / Alibaba `2` / HappyHorse `3` / MiniMax-H3 `3`（合计 **24** 款；原 Seedance `4` 款已于 `12-01` 下架；HappyHorse 与 MiniMax-H3 于 `12/05` 回归）。

---

## 4. 嵌入模型（0 款，12/01 已全部下架）

> 原 `qwen3-vl-embedding`、`qwen3.7-text-embedding`（2 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前嵌入模型在售数为 `0`。

---

## 5. 更新与巡检提示

> [!TIP]
> **2026-12-02 历史复核状态与巡检要点**
> - **当时快照**：`2026-12-02`；Go 计划 `updated_at` = `2026-11-30T01:50:42Z`，Pro 计划 `updated_at` = `2026-11-30T16:34:16Z`，最新模型更新 = **`2026-12-01T23:15:44Z`**（`deepseek-v4.1-flash-1017` / `glm-5.3` / `glm-5.3-flash`，37 款目录与单价无变化）。
> - **12-02 目录大幅精简（68 → 37 款，-31）**：
>   - **聊天（29 → 19）**：下架全系 Qwen（`qwen3.6-plus`、`qwen3.7-max`、`qwen3.7-plus`、`qwen3.8-flash`、`qwen3.8-max`）、全系 Kimi（`kimi-k2.7-code`、`kimi-k3`、`kimi-k3.1-pro`）、`deepseek-v4.1-flash-economy` 与 `MiniMax-M3.1-Flash`。
>   - **单价上调**：`glm-5.3-flashx`（`2026-12-01T16:06:10Z`）输入/输出由 `0.37 / 1.25` 调为 **`0.3944 / 1.3803`**，cache 读由 `0.075` 调为 **`0.1124`**。
>   - **多模态与嵌入（33+4+2 → 18+0+0）**：下架全部 4 款图像模型、全部 2 款嵌入模型，以及 15 款视频模型（全部 4 款 ByteDance Seedance、全部 7 款 HappyHorse、全部 4 款 MiniMax-H3）。
> - **计划档位**：Go `$9.9/月`（`$99/年`，pool `$100`，5h `$25`，周 `$50`，**20 并发**，70,000 req/5h）；Pro `$19.9/月`（`$199/年`，pool `$250`，5h `$50`，周 `$100`，**40 并发**，140,000 req/5h）。计划金额与并发无变化。
> - **早前下架（仍残留在 `model_limits` 中为 0 用量）**：`claude-fable-5-2`、`claude-haiku-5-5`、`claude-opus-5-5`、`claude-sonnet-5-5`（11-30）；`claude-fable-5-1`、`claude-haiku-4-5-20251001`、`claude-opus-4-6/4-7/4-8/5`、`claude-sonnet-4-6/5`（11-28）；`claude-fable-5`、`claude-opus-4-5-20251101`、`claude-sonnet-4-5-20250929`（11-26）。切勿据此判断在售。
> - **快捷巡检**：定时巡检直接拉取 `api.openkodo.dev/api/public/plans`，比对 `plans[].updated_at`、`models[].updated_at` 与 `models[].code` 集合即可。
