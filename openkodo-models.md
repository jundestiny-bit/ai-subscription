<div align="center">

# 📋 附录 A：OpenKodo 全量模型价目表

**基于 `openkodo.dev` 公开接口 `api/public/plans` 的全量模型定价、限额与倍率快照**

[![Snapshot](https://img.shields.io/badge/快照日期-2026--12--03-2563eb?style=flat-square)](./openkodo-models.md)
[![API Updated](https://img.shields.io/badge/接口更新-2026--12--03%2000%3A13Z-0891b2?style=flat-square)](https://api.openkodo.dev/api/public/plans)
[![Models](https://img.shields.io/badge/在售模型-36%20款-16a34a?style=flat-square)](#1-聊天模型18-款)
[![Concurrency](https://img.shields.io/badge/并发配额-Go%2020%20%2F%20Pro%2040-7c3aed?style=flat-square)](#5-更新与巡检提示)

[🏠 仓库首页](./README.md) · [📊 5家全量模型对照](./docs/models-matrix.md) · [📝 变更记录](./changelog.md) · [↩️ 返回 OpenKodo 详表](./docs/coding-plans.md#23-openkodoopenkododev全模型订阅按官方刊例价扣额度)

---

**本页目录**：[1. 聊天模型（18）](#1-聊天模型18-款) · [2. 图像模型（0）](#2-图像模型0-款1201-已全部下架) · [3. 视频模型（18）](#3-视频模型18-款) · [4. 嵌入模型（0）](#4-嵌入模型0-款1201-已全部下架) · [5. 更新与巡检提示](#5-更新与巡检提示)

</div>

> [!CAUTION]
> **高频变动预警**：OpenKodo **近期调整极其频繁**（目录、套餐权限与暗倍率一日多变），**本表数据可能已滞后或不准，使用前请务必在官网 [`openkodo.dev/models`](https://openkodo.dev/models) 与 [`openkodo.dev/pricing`](https://openkodo.dev/pricing) 核实最新数据**！

> [!NOTE]
> **数据源与口径说明**
> - **数据来源**：[`https://api.openkodo.dev/api/public/plans`](https://api.openkodo.dev/api/public/plans)（官网定价页直连的公开接口；页面表格为 JS 渲染，数值一律以接口为准）。
> - **计划级配额**：Go `$9.9/月`（`$99/年` · 月度池 `$100` · 5h `$25` / 70,000 次 · 周 `$50` · **并发 20** · 150 RPM · 3 Key）；Pro `$19.9/月`（`$199/年` · 月度池 `$250` · 5h `$50` / 140,000 次 · 周 `$100` · **并发 40** · 300 RPM · 6 Key）；Max `$99/月`（月度池 `$1,250`）。**12/03 起官网取消单模型上限（with no per-model ceiling）**。
> - **⚠️ 隐藏 `credit_multiplier` 暗倍率（重要）**：官网宣传「1 credit = $1」，但实测前端计价 JS（`index-DucM56XJ.js`）按 `Math.round(基准费用 × credit_multiplier)` 扣除套餐额度！`MiniMax` 为 **`1.0×`**、`Claude` 为 **`1.2×`**、`DeepSeek 1017/V4 Pro & GLM-5.2` 为 **`1.4×`**、`GLM-5.3 & 混元` 为 **`1.5×`**、`DeepSeek V4.1 Flash Eco` 高达 **`3.2×`**、`GPT-6.2/6.1` 为 **`4.3×`**（GPT 与混元基准价已按 `1/7.2` 调低）。
> - **峰谷价字段**：当前接口所有聊天模型 `cached_input` 读均未单独标价（`0`），仅部分模型保留非零 `offpeak_*` 字段；接口仍未返回峰谷时段定义（此前工作日 `UTC 01:00–04:00`、`06:00–10:00` 仅作历史参考 / 🔍 待核）。
> - **长上下文**：GPT 3 款模型的 `high_rate_threshold_tokens` 为 `272,000`，超过阈值按 `high_*` 字段计价，下表展示基准价与有效价。
> - **目录构成（`2026-12-03` 快照）**：共计 **36 款** = `18` 聊天 + `18` 视频（`12/03 00:13Z` 接口更新：`Claude Fable 5.2 / Opus 5.5 / Sonnet 5.5` 与 `deepseek-v4.1-flash-economy` 回归，GPT 精简为 3 款且与混元 4 系列大幅降价；`model_limits` 与 `model_limits_detail` 已清空为 `{}`）。

---

## 1. 聊天模型（18 款，含隐藏 `credit_multiplier` 有效单价对照）

> **读法**：**实际有效单价 = 基准单价 × `credit_multiplier`**（即套餐池里每百万 token 实际扣除的 credits）。注意 `deepseek-v4.1-flash-economy` 标价看似最低，但乘 `3.2×` 后有效单价为 **`$0.7680 / $3.0720`**，反而比 `1017`（`$0.4200 / $1.6800`）贵近一倍！

| 模型 ID | 厂商 | 基准 输入/输出 ($/M) | 暗倍率 | 有效 输入/输出 (credits/M) | cache 写 | 12/03 状态 |
| :--- | :--- | ---: | :---: | ---: | ---: | :--- |
| `MiniMax-M2.7` | MiniMax | `0.3000 / 1.2000` | **1.0×** | `0.3000 / 1.2000` | — | 在售 |
| `MiniMax-M2.7-highspeed` | MiniMax | `0.6000 / 2.4000` | **1.0×** | `0.6000 / 2.4000` | — | 在售 |
| `MiniMax-M3` | MiniMax | `0.6000 / 2.4000` | **1.0×** | `0.6000 / 2.4000` | — | 在售 |
| `claude-fable-5-2` | Anthropic | `8.0000 / 40.0000` | **1.2×** | `9.6000 / 48.0000` | 10.0000 | 🆕 12/03 回归 |
| `claude-opus-5-5` | Anthropic | `4.0000 / 20.0000` | **1.2×** | `4.8000 / 24.0000` | 5.0000 | 🆕 12/03 回归 |
| `claude-sonnet-5-5` | Anthropic | `2.0000 / 10.0000` | **1.2×** | `2.4000 / 12.0000` | 2.5000 | 🆕 12/03 回归 |
| `deepseek-v4-pro-0813` | DeepSeek | `1.3200 / 3.9600` | **1.4×** | `1.8480 / 5.5440` | — | 在售 |
| `deepseek-v4.1-flash-1017` | DeepSeek | `0.3000 / 1.2000` | **1.4×** | `0.4200 / 1.6800` | — | 在售 |
| `glm-5.2` | GLM | `1.4000 / 4.4000` | **1.4×** | `1.9600 / 6.1600` | — | 在售 |
| `glm-5.3` | GLM | `1.4000 / 4.4000` | **1.5×** | `2.1000 / 6.6000` | — | 在售 |
| `glm-5.3-flash` | GLM | `0.1500 / 0.5000` | **1.5×** | `0.2250 / 0.7500` | — | 在售 |
| `glm-5.3-flashx` | GLM | `0.3944 / 1.3803` | **1.5×** | `0.5915 / 2.0704` | — | 在售 |
| `hy4` | Hunyuan | `0.8333 / 2.5000` | **1.5×** | `1.2500 / 3.7500` | — | ⬇️ 降价 |
| `hy4-flash` | Hunyuan | `0.0694 / 0.2778` | **1.5×** | `0.1042 / 0.4167` | — | ⬇️ 降价 |
| `deepseek-v4.1-flash-economy` | DeepSeek | `0.2400 / 0.9600` | **3.2×** | **`0.7680 / 3.0720`** | — | ⚠️ 3.2× 暗倍率 |
| `gpt-6.1-terra` | GPT | `0.1389 / 0.6944` | **4.3×** | `0.5972 / 2.9861` | 0.0434 | ⬇️ 综合降价 |
| `gpt-6.2-astra` | GPT | `1.1111 / 5.5556` | **4.3×** | `4.7778 / 23.8889` | 0.3472 | ⬇️ 综合降价 |
| `gpt-6.2-sol` | GPT | `0.2778 / 1.3889` | **4.3×** | `1.1944 / 5.9722` | 0.0868 | ⬇️ 综合降价 |

> **厂商分布（18 款）**：GLM `4` / Anthropic `3` / DeepSeek `3` / GPT `3` / MiniMax `3` / Hunyuan `2`。注：官网 `openkodo.dev/pricing` 已于 `12/03` 明确 **取消单模型上限（with no per-model ceiling）**，所有模型共享总池（Go `$100` / Pro `$250` / 新增 Max `$99/月` `$1,250`）。

---

## 2. 图像模型（0 款，12/01 已全部下架）

> 原 `wan2.7-image`、`wan2.7-image-pro`、`qwen-image-3.0`、`qwen-image-3.0-pro`（4 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前图像模型在售数为 `0`。

---

## 3. 视频模型（18 款）

> 美元 / 秒（USD/s）；`分档` 为对应分辨率单价；`soundExtra` 为加音效附加费。

<details open>
<summary><b>🎬 展开 / 收起：18 款视频模型明细表（Vidu 10 · Kling 6 · Alibaba 2）</b></summary>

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

</details>

> **厂商分布**：Vidu `10` / Kling `6` / Alibaba `2`（合计 **18** 款；原 Seedance `4` 款、HappyHorse `7` 款、MiniMax-H3 `4` 款共 15 款已于 `12-01` 下架）。

---

## 4. 嵌入模型（0 款，12/01 已全部下架）

> 原 `qwen3-vl-embedding`、`qwen3.7-text-embedding`（2 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前嵌入模型在售数为 `0`。

---

## 5. 更新与巡检提示

> [!TIP]
> **2026-12-02 复核状态与巡检要点**
> - **当前快照**：`2026-12-02`；Go 计划 `updated_at` = `2026-11-30T01:50:42Z`，Pro 计划 `updated_at` = `2026-11-30T16:34:16Z`，最新模型更新 = **`2026-12-01T23:15:44Z`**（`deepseek-v4.1-flash-1017` / `glm-5.3` / `glm-5.3-flash`，37 款目录与单价无变化）。
> - **12-02 目录大幅精简（68 → 37 款，-31）**：
>   - **聊天（29 → 19）**：下架全系 Qwen（`qwen3.6-plus`、`qwen3.7-max`、`qwen3.7-plus`、`qwen3.8-flash`、`qwen3.8-max`）、全系 Kimi（`kimi-k2.7-code`、`kimi-k3`、`kimi-k3.1-pro`）、`deepseek-v4.1-flash-economy` 与 `MiniMax-M3.1-Flash`。
>   - **单价上调**：`glm-5.3-flashx`（`2026-12-01T16:06:10Z`）输入/输出由 `0.37 / 1.25` 调为 **`0.3944 / 1.3803`**，cache 读由 `0.075` 调为 **`0.1124`**。
>   - **多模态与嵌入（33+4+2 → 18+0+0）**：下架全部 4 款图像模型、全部 2 款嵌入模型，以及 15 款视频模型（全部 4 款 ByteDance Seedance、全部 7 款 HappyHorse、全部 4 款 MiniMax-H3）。
> - **计划档位**：Go `$9.9/月`（`$99/年`，pool `$100`，5h `$25`，周 `$50`，**20 并发**，70,000 req/5h）；Pro `$19.9/月`（`$199/年`，pool `$250`，5h `$50`，周 `$100`，**40 并发**，140,000 req/5h）。计划金额与并发无变化。
> - **早前下架（仍残留在 `model_limits` 中为 0 用量）**：`claude-fable-5-2`、`claude-haiku-5-5`、`claude-opus-5-5`、`claude-sonnet-5-5`（11-30）；`claude-fable-5-1`、`claude-haiku-4-5-20251001`、`claude-opus-4-6/4-7/4-8/5`、`claude-sonnet-4-6/5`（11-28）；`claude-fable-5`、`claude-opus-4-5-20251101`、`claude-sonnet-4-5-20250929`（11-26）。切勿据此判断在售。
> - **快捷巡检**：定时巡检直接拉取 `api.openkodo.dev/api/public/plans`，比对 `plans[].updated_at`、`models[].updated_at` 与 `models[].code` 集合即可。
