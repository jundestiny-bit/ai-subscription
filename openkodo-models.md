<div align="center">

# 📋 附录 A：OpenKodo 全量模型价目表

**基于 `openkodo.dev` 公开接口 `api/public/plans` 的全量模型定价、限额与倍率快照**

[![Snapshot](https://img.shields.io/badge/快照日期-2026--12--06-2563eb?style=flat-square)](./openkodo-models.md)
[![API Updated](https://img.shields.io/badge/接口更新-2026--12--05%2009%3A04Z-0891b2?style=flat-square)](https://api.openkodo.dev/api/public/plans)
[![Models](https://img.shields.io/badge/在售模型-38%20款-16a34a?style=flat-square)](#1-聊天模型14-款含-1206-实测倍率与真实单价对照)
[![Concurrency](https://img.shields.io/badge/并发配额-Go%2020%20%2F%20Pro%2040-7c3aed?style=flat-square)](#5-更新与巡检提示)

[🏠 仓库首页](./README.md) · [📊 5家全量模型对照](./docs/models-matrix.md) · [📝 变更记录](./changelog.md) · [↩️ 返回 OpenKodo 详表](./docs/coding-plans.md#23-openkodoopenkododev共享额度池历史暗倍率实测)

---

**本页目录**：[1. 聊天模型（14）](#1-聊天模型14-款含-1206-实测倍率与真实单价对照) · [2. 图像模型（0）](#2-图像模型0-款1201-已全部下架) · [3. 视频模型（24）](#3-视频模型24-款) · [4. 嵌入模型（0）](#4-嵌入模型0-款1201-已全部下架) · [5. 更新与巡检提示](#5-更新与巡检提示)

</div>

> [!CAUTION]
> **高频变动预警**：OpenKodo **近期调整极其频繁**（目录、套餐权限与暗倍率一日多变），**本表数据可能已滞后或不准，使用前请务必在官网 [`openkodo.dev/models`](https://openkodo.dev/models) 与 [`openkodo.dev/pricing`](https://openkodo.dev/pricing) 核实最新数据**！

> [!NOTE]
> **数据源与口径说明（`2026-12-06 09:56` 实时接口 + API 实测 + 官网对比）**
> - **数据来源**：[`https://api.openkodo.dev/api/public/plans`](https://api.openkodo.dev/api/public/plans)（`2026-12-06 09:53` 实时拉取；页面表格为 JS 渲染，数值以实时接口与真实 API 扣费为准）。
> - **计划级配额**：Go `$9.9/月`（`$99/年` · 月度池 `$100` · 5h `$25` / 70,000 次 · 周 `$50` · **并发 20** · 150 RPM · 3 Key）；Pro `$19.9/月`（`$199/年` · 月度池 `$250` · 5h `$50` / 140,000 次 · 周 `$100` · **并发 40** · 300 RPM · **20 Key**）；Max `$99/月`（`$990/年` · 月度池 `$1,250` · 5h `$250` · 周 `$500` · **并发 100** · 800 RPM · 20 Key，`coming_soon: true`）。
> - **12/06 接口 vs 官网冲突核查**：
>   1. **Haiku / Luna 已从接口下架（`40 → 38` 款）**：`12/05` 刚入目录但连续返回 `HTTP 503` 的 `claude-haiku-5-5` 与 `gpt-6-luna`，`12/06 09:53` 实时接口已全部移出、API 实测返回 **`HTTP 404 model_not_found`**；但 [Pricing](https://openkodo.dev/pricing)（仍展示 `11` 款、Haiku `soon`）与 [Billing](https://openkodo.dev/docs/billing)（仍称两款均包含）尚未同步下撤，存在文案冲突。
>   2. **模型参考额度 `model_allowances` vs 暗倍率**：接口 `model_limits` 为 `{}`，但 `model_allowances`（与定价页每模型 `$` 口径对应）暴露了分组折算率——Go 档 DS Flash `$100`（`1.0×`）、DS Pro `$80`（`1.25×`）、GLM/混元 `$70`（约 `1.3×–1.4×`）、GPT `$30`（约 `2.8×–3.3×`）；`MiniMax-M4` 则出现三方冲突（API `$100` vs Pricing `$15` vs Billing `$10`）。欢迎额度文档亦冲突（`getting-started` 称无、`billing` 称最高 `$10`）。
> - **⚠️ 隐藏暗倍率与 `12/05–12/06` 实测（重要）**：公开接口虽隐藏 `credit_multiplier` 字段，但 **`12/05 17:46` 与 `12/06 09:56` 两轮实测**（`Used` 响应头与 `Remaining` 实扣 `1:1` 一致）证实：**`Flash Eco` 高倍率坑已填平**（`2.38×` → 峰时 **`1.00×`**，今日触发谷时 **`0.46×`**）；**`GPT-6.2 Astra / Sol`** 今日微降至 **`2.80×–2.89×` / `2.67×–2.84×`**（`12/05` 为 `3.25×/3.16×`，折算后约常规 4 折）；**`gpt-6.1-terra`** 实测发现上游注入约 `5,225` 个隐藏系统提示 token，即使按含缓存 `1.63×` 计费，短请求单次实扣反高达 `843` micros（高于 `Astra` 的 `109`）；`GLM-5.3-Flash` **`1.31×`**、`GLM-5.3-FlashX` **`1.33×`**、`hy4-flash` **`1.05×`**；`MiniMax-M4` 标价已上调至 **`$1.05/$4.05`** 且 `12/06` 两次实测返回 **`HTTP 503 upstream_unavailable`**。
> - **权限与长上下文**：`claude-opus-5-5` 与 `claude-sonnet-5-5` 在 Go 档返回 `HTTP 403 model_not_in_plan`（限 `Pro / Max`）；`deepseek-v4-pro-0813` / `glm-5.3` / `hy4` 实测返回 `403 model_disabled`（控制台关闭）。GPT 3 款 `high_rate_threshold_tokens` 为 `272,000`，超阈按 `high_*` 计价。
> - **目录构成（`2026-12-06 09:53` 快照）**：共计 **38 款** = `14` 聊天（下架 `claude-haiku-5-5` 与 `gpt-6-luna`）+ `24` 视频（`18` 款套餐内 + `6` 款 `wallet_only` 仅钱包计费 `HappyHorse 1.1`×3 / `MiniMax-H3`×3）。

![OpenKodo 11/26–12/06 每日变动详单](./assets/openkodo-timeline-1126-1206.svg)

---

## 1. 聊天模型（14 款，含 `12/06` 实测倍率与真实单价对照）

> **读法**：**真实扣费单价 = 接口标价 × 实测倍率**。`deepseek-v4.1-flash-economy` 的 `2.38×` 高倍率坑已于 `12/05 17:08` 修复为 `1.00×` 峰时 / `0.46×` 谷时；已移出接口的 `claude-haiku-5-5` 与 `gpt-6-luna` 今日实测均返回 `404 model_not_found`。

| 模型 ID | 厂商 | 接口标价 ($/M) | `12/06` 实测倍率 | 真实扣费单价 ($/M) | 权限 / 状态 |
| :--- | :--- | ---: | :---: | ---: | :--- |
| `MiniMax-M4` | MiniMax | `1.0500 / 4.0500` | *(峰时约 `1.00×`)* | *(约 `$1.05 / $4.05`)* | ⚠️ `12/06` 实测 `503 upstream_unavailable`（`12/05` 已涨价） |
| `claude-opus-5-5` | Anthropic | `4.0000 / 20.0000` | *(12/03 曾为 1.2×)* | *(约 `4.80 / 24.00`)* | 🔒 限 `Pro / Max`（Go 403）；接口参考额度对应 `~1.19×` |
| `claude-sonnet-5-5` | Anthropic | `2.0000 / 10.0000` | *(12/03 曾为 1.2×)* | *(约 `2.40 / 12.00`)* | 🔒 限 `Pro / Max`（Go 403）；接口参考额度对应 `~1.19×` |
| `deepseek-v4-pro-0813` | DeepSeek | `1.3200 / 3.9600` | *(403 控制台关闭)* | *(参考额度 `$80` ≈ `1.25×`)* | 控制台默认关闭；谷价字段 `0.66 / 1.98` |
| `deepseek-v4.1-flash-1017` | DeepSeek | `0.3000 / 1.2000` | **`0.47×`** *(谷时)* | **`$0.14 / $0.56`** *(谷时)* | 全档可用 |
| `deepseek-v4.1-flash-economy` | DeepSeek | `0.2400 / 0.9600` | **`1.00×`** *(峰时)* / **`0.46×`** *(谷时)* | **`$0.24 / $0.96`** *(谷时 `$0.11 / $0.44`)* | ✅ 高倍率坑已填平（`12/05 17:08`） |
| `glm-5.3` | GLM | `1.4000 / 4.4000` | *(403 控制台关闭)* | *(参考额度 `$70` ≈ `1.43×`)* | 控制台默认关闭 |
| `glm-5.3-flash` | GLM | `0.1500 / 0.5000` | **`1.31×`** | **`$0.20 / $0.66`** | 全档可用 |
| `glm-5.3-flashx` | GLM | `0.3944 / 1.3803` | **`1.33×`** | **`$0.52 / $1.83`** | 全档可用 |
| `gpt-6.1-terra` | GPT | `0.1389 / 0.6944` | **`1.63×`** *(含缓存)* / `2.84×` *(纯短)* | **`$0.23 / $1.13`** *(另附注入提示)* | ⚠️ 实测注入 `~5,225` 系统 token，短请求反扣 `843` micros |
| `gpt-6.2-astra` | GPT | `1.1111 / 5.5556` | **`2.80×–2.89×`** | **`$3.11–$3.21 / $15.56–$16.06`** | ⬇️ 约常规 4 折（`12/05` 曾为 `3.25×`） |
| `gpt-6.2-sol` | GPT | `0.2778 / 1.3889` | **`2.67×–2.84×`** | **`$0.74–$0.79 / $3.71–$3.94`** | ⬇️ 约常规 4 折（`12/05` 曾为 `3.16×`） |
| `hy4` | Hunyuan | `0.8333 / 2.5000` | *(403 控制台关闭)* | *(参考额度 `$70` ≈ `1.43×`)* | 控制台默认关闭 |
| `hy4-flash` | Hunyuan | `0.0694 / 0.2778` | **`1.05×`** *(峰时)* | **`~$0.07 / $0.29`** | 全档可用 |

> **厂商分布（14 款聊天）**：DeepSeek `3` / GLM `3` / GPT `3` / Anthropic `2` / Hunyuan `2` / MiniMax `1`（`12/06` 已移出 `claude-haiku-5-5` 与 `gpt-6-luna`，接口 `404`）。共享月池（Go `$100` / Pro `$250` / Max `$1,250`，Max `coming_soon`），`model_allowances` 对应每模型折算参考额度。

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
| `happyhorse-1.1-t2v` | HappyHorse | 0.067 | `1080P` 0.090 · `480P` 0.034 · `wallet_only` |
| `happyhorse-1.1-i2v` | HappyHorse | 0.067 | `1080P` 0.090 · `480P` 0.034 · `wallet_only` |
| `happyhorse-1.1-r2v` | HappyHorse | 0.067 | `1080P` 0.090 · `480P` 0.034 · `wallet_only` |
| `MiniMax-H3` | MiniMax | 0.075 | `1080P` 0.120 · `wallet_only` |
| `MiniMax-H3-Highspeed` | MiniMax | 0.060 | `1080P` 0.060 · `wallet_only` |
| `MiniMax-H3-Max` | MiniMax | 0.066 | `1080P` 0.066 · `480P` 0.044 · `wallet_only` |

</details>

> **厂商分布**：Vidu `10` / Kling `6` / Alibaba `2` / HappyHorse `3` / MiniMax-H3 `3`（合计 **24** 款；其中 HappyHorse 3 款与 MiniMax-H3 3 款为 `wallet_only` 仅钱包按量计费、不占套餐额度；原 Seedance `4` 款已于 `12-01` 下架）。

---

## 4. 嵌入模型（0 款，12/01 已全部下架）

> 原 `qwen3-vl-embedding`、`qwen3.7-text-embedding`（2 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前嵌入模型在售数为 `0`。

---

## 5. 更新与巡检提示

> [!TIP]
> **2026-12-06 复核状态与巡检要点**
> - **当前快照**：`2026-12-06 09:53`；Go `updated_at` = `2026-12-03T08:46:03Z`，Pro `updated_at` = `2026-12-03T07:23:50Z`（`max_api_keys=20`），Max `updated_at` = `2026-12-03T10:27:25Z`（`coming_soon: true`），最新模型更新 = **`2026-12-05T09:04:25Z`**（共 **38** 款：`14` 聊天 + `24` 视频）。
> - **12-06 接口对比（40 → 38 款，-2）**：移出昨日刚上架但一直报 `503` 的 `claude-haiku-5-5` 与 `gpt-6-luna`（API 实测 `404`，官网 Pricing/Billing 页面尚未删净）。
> - **实测倍率和异常提示**：
>   - `Flash Eco` 的 `2.38×` 坑已修复（现峰时 `1.00×`、谷时 `0.46×`）；
>   - `gpt-6.2-astra`（`2.80×–2.89×`）与 `gpt-6.2-sol`（`2.67×–2.84×`）约常规 4 折；`gpt-6.1-terra` 实测上游注入 `~5,225` 系统提示 token，短请求反比 `Astra` 更贵；
>   - `MiniMax-M4` 标价已涨至 `$1.05/$4.05` 且今日实测 `HTTP 503 upstream_unavailable`。
> - **快捷巡检**：定时巡检拉取 `api.openkodo.dev/api/public/plans`（建议携带常规 `User-Agent` 防 WAF `1010`），比对 `plans[]`、`model_allowances`、`models[].updated_at` 与 `models[].code`；重点实测建议带 1 条极简 chat 请求核对 `X-OpenKodo-Credits-Used-Micros` 与 `prompt_tokens`。

<details>
<summary><b>📦 展开查看：2026-12-02 历史复核存档（68 → 37 款大精简）</b></summary>

- **当时快照**：`2026-12-02`；Go 计划 `updated_at` = `2026-11-30T01:50:42Z`，Pro 计划 `updated_at` = `2026-11-30T16:34:16Z`，最新模型更新 = **`2026-12-01T23:15:44Z`**（`deepseek-v4.1-flash-1017` / `glm-5.3` / `glm-5.3-flash`，37 款目录与单价无变化）。
- **12-02 目录大幅精简（68 → 37 款，-31）**：
  - **聊天（29 → 19）**：下架全系 Qwen（`qwen3.6-plus`、`qwen3.7-max`、`qwen3.7-plus`、`qwen3.8-flash`、`qwen3.8-max`）、全系 Kimi（`kimi-k2.7-code`、`kimi-k3`、`kimi-k3.1-pro`）、`deepseek-v4.1-flash-economy` 与 `MiniMax-M3.1-Flash`。
  - **单价上调**：`glm-5.3-flashx`（`2026-12-01T16:06:10Z`）输入/输出由 `0.37 / 1.25` 调为 **`0.3944 / 1.3803`**，cache 读由 `0.075` 调为 **`0.1124`**。
  - **多模态与嵌入（33+4+2 → 18+0+0）**：下架全部 4 款图像模型、全部 2 款嵌入模型，以及 15 款视频模型（全部 4 款 ByteDance Seedance、全部 7 款 HappyHorse、全部 4 款 MiniMax-H3）。
- **早前下架（曾残留在 `model_limits` 中为 0 用量）**：`claude-fable-5-2`、`claude-haiku-5-5`、`claude-opus-5-5`、`claude-sonnet-5-5`（11-30）；`claude-fable-5-1`、`claude-haiku-4-5-20251001`、`claude-opus-4-6/4-7/4-8/5`、`claude-sonnet-4-6/5`（11-28）；`claude-fable-5`、`claude-opus-4-5-20251101`、`claude-sonnet-4-5-20250929`（11-26）。

</details>
