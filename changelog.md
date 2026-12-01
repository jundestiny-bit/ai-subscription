# 📝 订阅制专题变更记录（Changelog）

> 本页仅记录**订阅制 Coding Plan 与编程工具**在每期复核时真实发生变化的数据，并标注复核时间。历史完整变动见 [deals-and-risks.md](./docs/deals-and-risks.md#5-历史缩水与变更记录年付前必查)。

---

## 2026-12-01 复核 & 专题建库

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo** | `2026-11-30T16:34:16Z`（`api.openkodo.dev/api/public/plans`） | **Pro 并发 `20 → 40`**（Go 保持 20；`requests_per_5h` Go 70k / Pro 140k、`RPM` 150 / 300）；`deepseek-v4.1-flash-1017` 于 `2026-11-30T15:17:28Z` 将 `offpeak_*` 归 `0`（仅 `V4 Pro 0813` 与 `V4.1 Flash Eco` 保留 50% offpeak） | Pro 重新获得 **2× 并发优势**；DeepSeek 1017 谷时半价字段已撤 |
| **DeepAI / CodingPass / CommandCode** | `2026-12-01` 官网实时复核 | DeepAI `BLACKFRIDAY` `data-ends=2026-12-03T23:59:00Z` 仍在有效期内；CodingPass `Dec 25` 早鸟提示仍在；CommandCode 12.26 相关标识仍在 | 12 月在期活动确认有效 |
| **全量模型对照表** | `2026-12-01`（官方页实时提取） | 新增 [docs/models-matrix.md](./docs/models-matrix.md)：补齐 **OpenCode Go（31款）**、**CodingPass（27款）**、**Atlas Cloud（17款倍率表）**、**OpenDesign（13款 Coding + 18款旗舰）** 全量模型表，并附热门模型跨 5 家横向对照表 | 与 `openkodo-models.md`（68款）形成 5 大主流平台完整对照 |
| **专题建库** | `2026-12-01` | 从 [jundestiny-bit/ai_event](https://github.com/jundestiny-bit/ai_event) 提取订阅制专题：剔除大厂通用消费级订阅、纯按量 API 中转、GPU 算力云及语音/图像按量计费内容；重构为 `README.md` + `docs/coding-plans.md` + `docs/ide-and-domestic.md` + `docs/deals-and-risks.md` + `openkodo-models.md` | 聚焦高性价比订阅制与避坑 |

---

## 2026-11-30 复核（同步自 ai_event）

| 平台 | 本轮变化 | 影响 |
| :--- | :--- | :--- |
| **OpenKodo** | 快照 11-30、接口 `plans[].updated_at=2026-11-30T01:50:42Z`、模型最新 `2026-11-29T09:39:52Z`；目录 **71 → 68**（聊天 32 → **29**），下架 Fable 5.2 / Haiku 5.5 / Opus 5.5 / Sonnet 5.5，新增 `hy4-flash`（0.5/2、cache 0.02、Go 30/3,500）；`hy4` **0.834/2.501 → 6/18**、cache 读 0.042 → 0.3、Pro **$150/6,000（×2.5）**，其余 Pro ×2；DeepSeek 三款表内改 API 基准价 1.32/3.96、0.3/1.2、0.24/0.96（offpeak 为基准 50%） | 峰谷时段定义接口未返回，标历史参考/待核；计划金额未变 |
| **OpenDesign** | 官方 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00`，可见层仍未渲染；年付首年折扣矛盾仍在 | 12/05 由历史/第三方升为官方 HTML 证据，可见文案仍待核 |
| **OpenCode / CommandCode / DeepAI / Atlas / FreeBuff** | OpenCode Go Gemini 4 Argon 50% off 官方 pricing 页无促销/日期 → 待核；CommandCode GO `$1` 官方含 API access with credits，独立 Provider API `$15` 页消失、现行 MOAT `$10/月·$60/年` 待核；DeepAI `BLACKFRIDAY` 官方 `data-ends=2026-12-03T23:59:00Z`（北京 12/04 07:59）；FreeBuff 补「11/3 前创建账号保留其他模型至下线」 | 价格 / 额度 / 并发无实质变化；DeepAI「无截止」口径作废 |
| **智谱 / Z.ai & Continue.dev** | 智谱 Coding Plan 季付 8 折 / 年付 7 折官方确认（原待核 #4 解除），GLM-5.4 已向 Coding Plan 全量开放（1.5× GLM-5.3 额度）；Continue.dev 已被 Cursor 收购、开源 agent 仍免费 | 国内 Coding Plan 选型确定性提升 |

---

## 2026-11-29 复核（同步自 ai_event）

| 平台 | 本轮变化 | 影响 |
| :--- | :--- | :--- |
| **OpenKodo** | **Pro 月度池 $200 → $250**（接口 `updated_at` = 11-28 07:48Z）；**聊天模型 40 → 32**、目录 **79 → 71**（下架 Fable 5.1、Haiku 4.5、Opus 4.6/4.7/4.8、Opus 5、Sonnet 4.6、Sonnet 5） | 价格 / 单模型月上限 / 并发不变；**Pro 的杠杆从 10.05× 升到 12.6×** |
| **CommandCode** | 版本 v1.93.4 → **v1.93.5**（441 个版本） | 价格 / 额度不变 |
| **CodingPass** | Claude 线旗舰估算改为双档：Studio **51,300 Opus / 30,500 Fable**、Ultra **103,000 / 61,000** | 早鸟价与 12/26 涨价不变 |
| **DeepAI** | **新增黑五**：码 `BLACKFRIDAY` 30% off，首月 Pro $6.99 / Mega $20.99 / Giga $69.99 | — |
| **FreeBuff** | 「Unlimited」区确认为 **5 款**：Beam 1.0 / Nemotron 3.5 Lightning / Glyph Cluster / Solar Pro 4 / Solar Mini 4 | 「疑为轮换」待核解除 |
| **GitHub Copilot** | Fusion 模型费 30% off **延长至 12/31**（原记 11/30） | 决策窗口变宽 |
