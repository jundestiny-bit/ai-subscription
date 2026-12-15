<div align="center">

# 📋 附录 A：OpenKodo 全量模型价目表

**基于 `openkodo.dev` 公开接口 `api/public/plans` 的全量模型定价、限额与倍率快照**

[![Snapshot](https://img.shields.io/badge/快照日期-2026--12--15-2563eb?style=flat-square)](./openkodo-models.md)
[![API Updated](https://img.shields.io/badge/接口更新-2026--12--15%2010%3A35-0891b2?style=flat-square)](https://api.openkodo.dev/api/public/plans)
[![Models](https://img.shields.io/badge/在售模型-47%20款-16a34a?style=flat-square)](#1-聊天模型20-款含-1207--1215-实测倍率与真实单价对照)
[![Status](https://img.shields.io/badge/推荐状态-⚠️%2042%20避坑观察-dc2626?style=flat-square)](#1-聊天模型20-款含-1207--1215-实测倍率与真实单价对照)

[🏠 仓库首页](./README.md) · [📊 6家全量模型对照](./docs/models-matrix.md) · [📝 变更记录](./changelog.md) · [↩️ 返回 OpenKodo 避坑专节](./docs/coding-plans.md#34-openkodoopenkododev-避坑观察恢复评分-42--21中立定性--风险提示)

---

**本页目录**：[1. 聊天模型（20）](#1-聊天模型20-款含-1207--1215-实测倍率与真实单价对照) · [2. 图像模型（3 · 仅钱包）](#2-图像模型3-款1207-2344-回架仅-wallet_only) · [3. 视频模型（24）](#3-视频模型24-款1207-已全部移至-wallet_only) · [4. 嵌入模型（0）](#4-嵌入模型0-款1201-已全部下架) · [5. 更新与巡检提示](#5-更新与巡检提示)

</div>

> **12/10 官方目录补充（不改写 12/09 接口快照）**：[目录](https://openkodo.ai/models)已列出 `subq-savant-1.4`，4M 上下文，支持图像、工具及结构化输出；[官方公告](https://x.com/OpenKodo/status/2130665239100485859)称免费至 12/13，未公布准确截止时刻。目录标价不等于账户实扣、套餐可用性或留存承诺；44 款仅为 12/09 接口快照，不按新增公告推算当前总数。
>
> **12/12 公开目录复核**：[官网](https://openkodo.ai/models)展示 39 款（聊天 12、图像 3、视频 24），未列 GPT-6.3 Astra，不据预告认定已开放。公开目录与 `12/11` 接口快照口径不同，不能据此推断下架数量或套餐权限。
>
> **12/13 公开目录与套餐权限**：[目录](https://openkodo.ai/models)显示 **38 款**（聊天 11、图像 3、视频 24），未列 SubQ 或 GPT；下表仍按本库当日 `api/public/plans` 的 **46 款**统计。接口给出 Go 的 Astra 额度，但[套餐页](https://openkodo.ai/pricing)写明 GPT / Claude 旗舰从 Pro 起。**Go 能否使用 6.3 Astra 待实测**。
>
> **GPT-6.3 Astra 半价**：[官方公告](https://x.com/OpenKodo/status/2131745336968561129)列出每百万输入 / 输出 `$4 / $20`，[套餐页](https://openkodo.ai/pricing)标至 `12/15`（未注明时刻、时区）。[计费页](https://openkodo.ai/docs/billing)注明 **Max / Ultra** 可锁当期半价。原公告仅明确 Max：窗口内新购、升级或续费 Max 可锁定当期（月付 1 个月、年付 12 个月），已付费 Max 自动享至当期结束。Max 每月最多相当于原价 `$250` 的用量，不与接口 `$125` 相加；不据此推定 Ultra 也有相同上限或 Max 首月折扣。未验证实际扣费。
>
> **12/15 10:35 实时接口与实测增量（`46 → 47` 款：`20` 聊天 + `3` 图像 + `24` 视频）**：① **`08:52` 新上 `deepseek-v4.1-flash-1214`**（`$0.30 / $1.20 / $0.006`，谷时 `$0.15 / $0.60`，`1M/64K`；Lite `$40` / Go `$100` / Pro `$250` / Max&Ultra 无单模型帽；实测非谷时 **`0.98×`**）；② **`gpt-6.3-astra` 翻倍涨回 `10.00×`**（半价窗口到期，实测 `464 → 4,640 μ$`，等效 `$80/$400`）；③ **`plan_promo`（原 Max 20% off）接口已变为 `None`**；④ `gpt-6-luna` 仍 `404`、`muse-ember-1.1` 仍 `0 micros`。
>
> **12/14 09:28 实时接口复核**：`api/public/plans` 已正式写入第 5 档 **`ultra`**（官网 `$500/月`·月池 `$6,250`·`250` Keys），各模型硬上限为 Max 的 `2×–5×`（`DS V4.1 Flash 1017` `$6,250`、`GLM-5.3` `$4,375`、`DS Flash Eco` `$2,500`、`MiniMax-M4` `$750`、`Astra/Opus/Sonnet/Fable` `$625`）；`46` 款模型标价与 `allowances_enforced: true` 均无变动。

> [!CAUTION]
> **🚫 明确不推荐购买（`2026-12-07 01:13` 实测确认）**：
> 1. **硬限额全面回滚**：`api/public/plans` 新增 `"allowances_enforced": true`，推翻 `12/03` “无单模型上限”承诺；**Go 档（`$9.9`）被移出 `gpt-6.2-astra`、`gpt-6.2-sol`、`gpt-6.1-terra`、`glm-5.3-flashx`**（实测返回 **`HTTP 402 wallet_required`**），**MiniMax-M4 Go 上限暴砍 `-85%`（`$100 → $15`）**；**Pro 档（`$19.9`）主力模型上限暴砍 `67%–88%`**（`Claude Opus/Sonnet 5.5` `$210 → $25`、`MiniMax-M4` `$250 → $30`、`GLM-5.3-FlashX` `$175 → $25`、`GPT-6.2 Astra` `$75 → $25`）。
> 2. **暗倍率反弹且所有视频踢出套餐**：新回架的 `claude-haiku-5-5`（标价 `$0.10/$0.50`）实测倍率高达 **`4.69×`**（真实 **`$0.47/$2.34`**）；`MiniMax-M4` 实测 **`1.44×`**（真实 **`$1.15/$4.46`**）；**全部 `24` 款视频模型已改为 `wallet_only: true`**（套餐额度不再覆盖任何视频）。规则高频朝令夕改，**现阶段明确不推荐购买**！

> [!NOTE]
> **数据源与口径说明（`2026-12-09 10:17` 实时接口增量复核）**
> **数据来源**：[`https://api.openkodo.dev/api/public/plans`](https://api.openkodo.dev/api/public/plans)（`12/07 01:13` 实测定性，并于 **`2026-12-13`** 实时拉取确认；`allowances_enforced: true` 及 Go/Pro 砍额均无松动）。
> - **`12/13` 实时接口复核（仍 `46` 款：`19` 聊天 + `3` 图像 `wallet_only` + `24` 视频 `wallet_only`）**：① **`subq-savant-1.4`** 已从公开接口移除（`12/13` 限免窗口到期）；② `12/12 13:17 UTC` 新增 **`gpt-6.3-astra`**（标价 `$8.00 / $40.00 / $0.40`），Go `$10 / 70次`、Pro `$25 / 180次`、Max `$125 / 910次`（Lite 不可用，尚未实测是否同样存在 `10×` 阴阳账单）。
> - **`12/11 10:08` 价格与实测复核（仍 `46` 款）**：① **`subq-savant-1.4`** 接口标价已于 `12/10 21:54` / `12/11 01:17` 从 `0/0/0` 改标 **`$0.10 / $0.50 / $0.01`**（`daily_request_limit: 1,000`），但 `12/11 10:08` API Key 实测 `123 tokens` 暂仍返回 **`used=0`**（随时可能切回扣费）；② **`gpt-6-luna`** 从 `404` 恢复可用（Go `$20 / 9,300次`），实测 `4,392` 入（`4,224` 缓存）+ `9` 出，理论 `63.54 μ$` 实扣 **`315 μ$（`4.96×` 暗倍率，约 `$0.50/$2.48`）**；③ **`muse-ember-1.1`** 实测仍 `0 micros`。
> - **`12/10 18:01` GPT 下放 Go + 阴阳账单复发实测（`45 → 46` 款，回架 `gpt-6-luna`）**：`gpt-6.2-astra`（Go `$10 / 70次`）与 `gpt-6.2-sol`（Go `$15 / 440次`）下放至 Go 档，但真实 API Key + 后台账单对账发现**阴阳账单复发**：`astra` 后台显示 `$0.003731`（`~1.06×`），实际 `remaining-micros` 扣 **`37,310 μ$`（后台显示的 `10.00×` / 标价 `10.57×`）**；`sol` 后台显示 `$0.001058`（`~1.07×`），实扣 **`6,223 μ$`（后台显示 `5.88×` / 标价 `6.32×`）**；每次调用代理自带 `~5.2K` 缓存开销；`gpt-6.1-terra` 仍返回 `402 wallet_required`。
> - **`12/09 21:50 ~ 12/10 09:54` 新增模型（`44 → 45` 款：`18` 聊天 + `3` 图像 + `24` 视频）**：新增 **`subq-savant-1.4`**（SubQ，`4M` 上下文 / `4M` 输出，接口标价 **`0 / 0 / 0`**、限免至 `12/13`，每日上限 `1,000` 次，四档可用）；**`muse-ember-1.1`** 于 **`12/10 09:52`** 再次实测 `115 tokens` 仍返回 `x-openkodo-credits-used-micros: 0`；`glm-5.3` / `glm-5.3-flash` 于 `12/10 03:17` 刷新时间戳。
>   - `12/07 23:44` 回架 `3` 款图像（`qwen-image-3.0` / `wan2.7-image` / `wan2.7-image-pro`），但全部标记 **`wallet_only: true`**（仅限钱包按量，不计入套餐）。
>   - `deepseek-v4.1-flash-1017` 与 `economy` 恢复显式 `offpeak` 半价字段（`$0.15 / $0.003 / $0.60`）；`12/09 00:03` `glm-5.3` / `-flash` / `-flashx` / `hy4-flash` 新增 `vision` 能力标签；`MiniMax-M4` 于 `09:50` 刷新时间戳。
>   - `Lite` 仅覆盖 `6` 款基础开源模型；`model_requests` 显示高价模型的 `five_hour` 与 `monthly` 请求上限设为同一天花板（如 Pro `Opus` `360` 次、`Astra` `180` 次）。
> - **计划级配额（原接口 4 档，官网新增 Ultra 见上）**：
>   - **Lite（新增）**：`$4.99/月`（`$49.90/年` · 月度池 `$40` · 5h `$10` · 周 `$20` · **并发 5** · 1 Key）；
>   - **Go**：`$9.90/月`（`$99/年` · 月度池 `$100` · 5h `$25` · 周 `$50` · **并发 20** · 3 Key）；
>   - **Pro**：`$19.90/月`（`$199/年` · 月度池 `$250` · 5h `$50` · 周 `$100` · **并发 40** · 20 Key）；
>   - **Max**：`$99.00/月`（`$990/年` · 首促 `20% off` 至 `12/31` · 月度池 `$1,250` · 5h `$400` · 周 `$625` · **并发 200** · 100 Key · `coming_soon: false`）。
> - **12/07 核心变化（38 → 40 款：`16` 聊天 + `24` 视频）**：
>   - 重新上架 **`claude-haiku-5-5`**（`$0.10/$0.50`，`go/pro/max`，实测 **`4.69×`**）与 **`claude-fable-5-2`**（`$8.00/$40.00`，**仅限 `max`**）；`gpt-6-luna` 仍为下架状态（`HTTP 404 model_not_found`）。
>   - GPT 3 款（`astra/sol/terra`）恢复 `7.2×` 原价标价（`$8/$40`、`$2/$10`、`$1/$5`）并**从 Go 档移除（`402 wallet_required`）**；`deepseek-v4.1-flash-economy` 涨回 `$0.30/$1.20`（与 `1017` 持平，谷时 `0.47×`）；`MiniMax-M4` 调回 `$0.80/$3.10` 但实测倍率 **`1.44×`**（真实 **`$1.15/$4.46`**）；`hy4-flash` 实测谷时 **`0.78×`**。
>   - **24 款视频模型全部转为 `wallet_only: true`**（Kling `6` + Vidu `10` + Wan `2` + HappyHorse `3` + MiniMax-H3 `3`），套餐额度内视频归零。

![OpenKodo 11/26–12/07 每日变动详单](./assets/openkodo-timeline-1126-1206.svg)

---

## 1. 聊天模型（20 款，含 `12/07` & `12/15` 实测倍率与真实单价对照）

> **读法**：**真实扣费单价 = 接口标价 × 实测倍率**。`allowances_enforced: true` 生效后，各档按 `model_allowances` 硬封顶，超额或无权限均返回 `402 wallet_required`。

| 模型 ID | 厂商 | 接口标价 ($/M) | `12/07` 实测倍率 | 真实扣费单价 ($/M) | 12/07 权限与单模型硬上限（Go / Pro / Max） |
| :--- | :--- | ---: | :---: | ---: | :--- |
| `claude-fable-5-2` | Anthropic | `8.0000 / 40.0000` | *（原四档仅 Max）* | *（待测）* | 🔒 **原四档仅限 `Max`**（Go `402`）；Max `$125` |
| `claude-opus-5-5` | Anthropic | `4.0000 / 20.0000` | *（12/03 曾为 1.2×）* | *（约 `4.80 / 24.00`）* | 🔒 限 `Pro / Max`（Go `402`）；**Pro 暴砍 `-88%`（`$210 → $25`）** / Max `$125` |
| `claude-sonnet-5-5` | Anthropic | `2.0000 / 10.0000` | *（12/03 曾为 1.2×）* | *（约 `2.40 / 12.00`）* | 🔒 限 `Pro / Max`（Go `402`）；**Pro 暴砍 `-88%`（`$210 → $25`）** / Max `$125` |
| `claude-haiku-5-5` | Anthropic | `0.1000 / 0.5000` | **`4.69×`** | **`$0.47 / $2.34`** | ⚠️ 12/07 重新上架即暗加 **`4.69×`**；Go `$20` / Pro `$50` / Max `$250` |
| `gpt-6.3-astra` | GPT | `8.0000 / 40.0000` | 🔺 **`10.00×`** *(12/15 实测)* | **`$80.00 / $400.00`** | ⚠️ `12/15` 半价窗口到期后从 `5.24×` 涨回 **`10.00×`**；Go `$10 / 70次` · Pro `$25` · Max `$125` |
| `gpt-6.2-astra` | GPT | `8.0000 / 40.0000` | **`10.57×`** *(12/10 实测)* | **`~$84.5 / $422.6`** | ⚠️ **12/10 下放 Go（仅 `$10 / 70次`）**；后台显示 `$0.003731` 实扣 **`37,310 μ$`（`10.00×` 阴阳账单）**；Pro `$25` / Max `$125` |
| `gpt-6.2-sol` | GPT | `2.0000 / 10.0000` | **`6.32×`** *(12/10 实测)* | **`~$12.6 / $63.2`** | ⚠️ **12/10 下放 Go（仅 `$15 / 440次`）**；后台显示 `$0.001058` 实扣 **`6,223 μ$`（`5.88×` 阴阳账单）**；Pro `$50` / Max `$250` |
| `gpt-6.1-terra` | GPT | `1.0000 / 5.0000` | *（仍未下放 Go）* | *（Pro 仅 `$50`）* | ❌ **Go 仍踢出（`12/10` 实测 `402 wallet_required`）**；Pro `$50` / Max `$250` |
| `gpt-6-luna` | GPT | `0.1000 / 0.5000` | **`4.96×`** *(12/11 实测)* | **`~$0.50 / $2.48`** | ⚠️ **`12/11` 恢复 `200` 可用**（Go `$20 / 9,300次`），但实测自带 `4.2K` 缓存且暗加 **`4.96×` 倍率** |
| `MiniMax-M4` | MiniMax | `0.8000 / 3.1000` | **`1.44×`** | **`$1.15 / $4.46`** | ⚠️ **Go 暴砍 `-85%`（`$100 → $15`） / Pro 暴砍 `-88%`（`$250 → $30`）** / Max `$150` |
| `deepseek-v4-pro-0813` | DeepSeek | `1.3200 / 3.9600` | *（参考额度约 `1.43×`）* | *（约 `1.89 / 5.66`）* | Go `$80 → $70` / Pro `$200 → $175` / Max `$875` |
| `deepseek-v4.1-flash-1214` | DeepSeek | `0.3000 / 1.2000` | **`0.98×`** *(12/15 非谷时)* | **`$0.30 / $1.20`** | 🆕 `12/15 08:52` 上架；Lite `$40` / Go `$100` / Pro `$250` / Max&Ultra 无单模型帽；谷时 `$0.15/$0.60` |
| `deepseek-v4.1-flash-1017` | DeepSeek | `0.3000 / 1.2000` | **`0.98×`** *(非谷)* / **`0.49×`** *(谷时)* | **`$0.30/$1.20`** *(谷半)* | Go `$100` / Pro `$250` / Max `$1,250` |
| `deepseek-v4.1-flash-economy` | DeepSeek | `0.3000 / 1.2000` | **`0.47×`** *(谷时)* | **`$0.14 / $0.56`** *(谷时)* | ⚠️ 标价由 `0.24/0.96` 涨至 **`0.30/1.20`**；Go `$100` / Pro `$250` |
| `glm-5.3` | GLM | `1.4000 / 4.4000` | *（参考额度 `1.00×`）* | *（约 `1.40 / 4.40`）* | Go `$70 → $100` / Pro `$175 → $250` / Max `$1,250` |
| `glm-5.3-flash` | GLM | `0.1500 / 0.5000` | **`1.31×`** | **`$0.20 / $0.66`** | Go `$70` / Pro `$175` / Max `$875` |
| `glm-5.3-flashx` | GLM | `0.3700 / 1.2500` | *（已移出 Go）* | *（Pro 仅 `$25`）* | ❌ **Go 踢出（`402 wallet_required`）**；**Pro 暴砍 `-86%`（`$175 → $25`）** / Max `$125` |
| `hy4` | Hunyuan | `0.8340 / 2.5010` | *（参考额度约 `1.43×`）* | *（约 `1.19 / 3.58`）* | Go `$70` / Pro `$175` / Max `$875` |
| `hy4-flash` | Hunyuan | `0.0700 / 0.2810` | **`0.78×`** *(谷时)* | **`$0.05 / $0.22`** *(谷时)* | Go `$70 → $100` / Pro `$175 → $250` / Max `$1,250` |
| `muse-ember-1.1` | Meta (`Muse`) | `0.0700 / 0.3500` | **`0.00×`** *(12/11 10:08 实测)* | **`$0 / $0`** *(12/11 实测)* | 🆕 `Lite/Go/Pro/Max` 可用（`1M/512K`）；标价 `$0.07/$0.35` 但 `12/09–12/11` 实测均 `0 micros`；[目录](https://openkodo.ai/models)标免费至 `12/16`（未注明时刻、时区）；[官方回复](https://x.com/OpenKodo/status/2132038351289201058)确认当前免费，积分制仍在设计；[12/14 确认单并发](https://x.com/OpenKodo/status/2132175400457617774)，未说明按账户还是 Key |

> **厂商分布（19 款聊天 · `12/13` 实时）**：Anthropic `4` / GPT **`5`**（`subq-savant-1.4` 已下线，新增 `gpt-6.3-astra`） / DeepSeek `3` / GLM `3` / Hunyuan `2` / Meta `1` / MiniMax `1`。`allowances_enforced: true` 下，各档均按 `model_allowances` 硬封顶，不再按全月池共享任意比例。

---

## 2. 图像模型（3 款，`12/07 23:44` 回架，仅 `wallet_only`）

> 此前 `12/01` 下架的 `4` 款图像中，有 `3` 款于 `2026-12-07T15:44Z`（北京 `23:44`）重新上架，但全部标 **`wallet_only: true`**（不走任何套餐额度）；`qwen-image-3.0-pro` 仍缺席。

| 模型 ID | 厂商 | 按张单价 ($/张) | 文本折算 ($/M) | 备注 |
| :--- | :--- | ---: | ---: | :--- |
| `qwen-image-3.0` | Qwen | `0.026987` | `0.18 / 0.72` | 输入参考图 `$0.002999/张` · `wallet_only` |
| `wan2.7-image` | Alibaba | `0.029985` | `0.18 / 0.72` | `wallet_only` |
| `wan2.7-image-pro` | Alibaba | `0.074963` | `0.18 / 0.72` | 支持 `4k` · `wallet_only` |

---

## 3. 视频模型（24 款，12/07 已全部移至 `wallet_only`）

> 美元 / 秒（USD/s）；**`12/07` 起全系 24 款视频均已设为 `wallet_only: true`（不计入任何套餐额度，仅限钱包按量扣费）**。

<details open>
<summary><b>🎬 展开 / 收起：24 款视频模型明细表（Vidu 10 · Kling 6 · Alibaba 2 · HappyHorse 3 · MiniMax-H3 3 · 全系 wallet_only）</b></summary>

| 模型 ID | 厂商 | 基准 ($/s) | 分档 ($/s) |
| :--- | :--- | ---: | :--- |
| `wan3.0-video` | Alibaba | 0.100 | `1080P` 0.200 · `480P` 0.050 · `720P` 0.100 · `wallet_only` |
| `wan3.0-video-prime` | Alibaba | 0.140 | `1080P` 0.280 · `480P` 0.068 · `720P` 0.140 · `wallet_only` |
| `kling-3.0` | Kling | 0.084 | `1080P` 0.112 · `4K` 0.420 · `720P` 0.084 · `1080P+sound` 0.168 · `wallet_only` |
| `kling-3.0-i2v` | Kling | 0.084 | `1080P` 0.112 · `4K` 0.420 · `720P` 0.084 · `1080P+sound` 0.168 · `wallet_only` |
| `kling-3.0-motion-control` | Kling | 0.126 | `1080P` 0.168 · `720P` 0.126 · `wallet_only` |
| `kling-3.0-omni` | Kling | 0.084 | `1080P` 0.112 · `4K` 0.420 · `720P` 0.084 · `1080P+ref` 0.168 · `wallet_only` |
| `kling-3.0-turbo` | Kling | 0.112 | `1080P` 0.140 · `720P` 0.112 · `wallet_only` |
| `kling-3.0-turbo-i2v` | Kling | 0.112 | `1080P` 0.140 · `720P` 0.112 · `wallet_only` |
| `viduq3` | Vidu | 0.053 | `1080P` 0.066 · `540P` 0.031 · `720P` 0.053 · `wallet_only` |
| `viduq3-mix` | Vidu | 0.106 | `1080P` 0.128 · `720P` 0.106 · `wallet_only` |
| `viduq3-pro` | Vidu | 0.088 | `1080P` 0.106 · `540P` 0.040 · `720P` 0.088 · `wallet_only` |
| `viduq3-pro-fast` | Vidu | 0.053 | `1080P` 0.066 · `720P` 0.053 · `wallet_only` |
| `viduq3-pro-i2v` | Vidu | 0.088 | `1080P` 0.106 · `540P` 0.040 · `720P` 0.088 · `wallet_only` |
| `viduq3-pro-start-end` | Vidu | 0.088 | `1080P` 0.106 · `540P` 0.040 · `720P` 0.088 · `wallet_only` |
| `viduq3-turbo` | Vidu | 0.053 | `1080P` 0.057 · `540P` 0.031 · `720P` 0.053 · `wallet_only` |
| `viduq3-turbo-i2v` | Vidu | 0.053 | `1080P` 0.057 · `540P` 0.031 · `720P` 0.053 · `wallet_only` |
| `viduq3-turbo-r2v` | Vidu | 0.044 | `1080P` 0.057 · `540P` 0.018 · `720P` 0.044 · `wallet_only` |
| `viduq3-turbo-start-end` | Vidu | 0.053 | `1080P` 0.057 · `540P` 0.031 · `720P` 0.053 · `wallet_only` |
| `happyhorse-1.1-t2v` | HappyHorse | 0.140 | `1080P` 0.180 · `480P` 0.070 · `wallet_only` |
| `happyhorse-1.1-i2v` | HappyHorse | 0.140 | `1080P` 0.180 · `480P` 0.070 · `wallet_only` |
| `happyhorse-1.1-r2v` | HappyHorse | 0.140 | `1080P` 0.180 · `480P` 0.070 · `wallet_only` |
| `MiniMax-H3` | MiniMax | 0.080 | `1080P` 0.130 · `768P` 0.080 · `wallet_only` |
| `MiniMax-H3-Highspeed` | MiniMax | 0.060 | `768P` 0.060 · `480P` 0.040 · `wallet_only` |
| `MiniMax-H3-Max` | MiniMax | 0.080 | `768P` 0.080 · `480P` 0.050 · `wallet_only` |

</details>

> **厂商分布**：Vidu `10` / Kling `6` / Alibaba `2` / HappyHorse `3` / MiniMax-H3 `3`（合计 **24** 款，**`12/07` 起 100% 为 `wallet_only`**，不再占用任何套餐额度）。

---

## 4. 嵌入模型（0 款，12/01 已全部下架）

> 原 `qwen3-vl-embedding`、`qwen3.7-text-embedding`（2 款）已于 `2026-12-01` 从 `api/public/plans` 目录移除，当前嵌入模型在售数为 `0`。

---

## 5. 更新与巡检提示

- **官方 CLI（12/12 复核）**：[CLI 用量文档](https://openkodo.ai/docs/cli#usage)的 `ok usage --percent` 可查套餐月度、5 小时及 7 天用量，不发推理请求。CLI 将 5h/7d 描述为随用量到期逐步释放的滚动窗口；[同一用量端点的 API 文档](https://openkodo.ai/docs/api#subscription-usage-for-quota-plugins)则称按计费周期起点划分固定区间、到期恢复。实际重置行为未实测，不据倒计时承诺整池恢复。API 的旧 `*_micros` 字段是套餐用量单位，不是现金余额；查看实付仍以账单为准。

> [!TIP]
> **2026-12-07 历史复核与巡检要点（🚫 不推荐购买）**
> - **历史快照**：`2026-12-07 01:13`；`allowances_enforced: true`、`plan_promo` 为 Max 首促 `20% off`（至 `12/31`），套餐扩展为 `Lite / Go / Pro / Max` 四档，共 **40** 款模型（`16` 聊天 + `24` 视频，视频全数 `wallet_only`）。
> - **核心结论**：Go 档被移出 GPT 三款与 GLM-5.3-FlashX（`402`），Pro 档主力模型上限暴砍 `67%–88%`，Haiku 回架即带 `4.69×` 暗倍率、M4 实测 `1.44×` 且 Go/Pro 额度暴砍 `85%–88%`。规则高频朝令夕改，**现阶段明确不推荐购买**。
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
