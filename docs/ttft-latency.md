<div align="center">

# ⚡ 主力订阅 TTFT（首字延迟）与速度反馈速览（v1 预览）

[![Last Reviewed](https://img.shields.io/badge/复核时间-2026--12--18%2018%3A30-2563eb?style=for-the-badge)](../changelog.md#2026-12-18-复核)
[![Scope](https://img.shields.io/badge/覆盖范围-20%20家主力订阅（11%20海外%20%2B%209%20国内）-059669?style=for-the-badge)](#一海外主力订阅11-家)

[↩ 返回首页](../README.md) · [🌍 海外 11 家](#一海外主力订阅11-家) · [🇨🇳 国内 9 家](#二国内主力订阅9-家) · [📏 按量对照](#三按量-api-对照基准禁止直接套用订阅池)

</div>

> [!IMPORTANT]
> **为什么多数平台标 `🔍 无公开 TTFT`？**
> 1. **订阅池 ≠ 按量 API**：第三方跑分站（如 Artificial Analysis / Tokenmeter）主要测按量标准接口，而 Coding Plan / Token Plan 常走独立限流或共享队列；两者延迟不能混用。
> 2. **TTFT ≠ TPS**：厂商或社区常报 `tok/s`（首字后的生成速度），不等同于用户等出第一个字的时间（TTFT）。
> 3. **网络与时段敏感**：海外订阅对中国直连用户的 TTFT 受跨境链路与高峰排队影响极强；**本页只收录有公开状态页、第三方实测或明确社区反馈的数据，无公开实测一律标 `🔍 无公开 TTFT`，不做估算或拼凑均值。**

---

## 一、海外主力订阅（11 家）

| 平台 | 口径属性 | TTFT（首字延迟） | 统计维度 / 地区 / 时段 | TPS（生成速度） | 排队 / 故障 / 稳定性反馈 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[OpenCode Go](./coding-plans.md)** | 订阅通道 | Status 标称 `3.2s`；[Issue `#57403`](https://github.com/anomalyco/opencode/issues/57403) 实测 **`P50 = 6.7s` / `P95 = 51.8s`**（尾延迟可达 5 分钟）；`#57055` `401k` 热缓存 `4.1s–236.1s` | 社区用户日志（30 分钟 128 reqs），`deepseek-v4.1-flash` (`1017`) | 较官方 / CommandCode 慢约 `30%`（`v2.3.0` 起改为自首字起算） | 高峰/长上下文排队明显，约 `30%` 请求首字前卡 `~110s` 报 `unexpected EOF`，偶发 `503 / CF 524` |
| **[OpenDesign](./coding-plans.md)** | 订阅/网关实测 | 7 天多网关横评区间 **`1.95s – 12.8s`**（阅微堂摘要未拆出 OpenDesign 单行数值） | 阅微堂 7 天实测（2026-11-13），DeepSeek 套餐线路对比 | 中位 **`55 – 184 tok/s`** | 评测明确提示“快的线路反而不稳”（官方博客 `0.7s` 仅作概念示例，非 SLA） |
| **[OpenKodo](./coding-plans.md#34-openkodoopenkododev-避坑观察恢复评分-42--21)** | 订阅通道（官方状态页） | **`ego-browser` 实查 [status](https://openkodo.ai/status)（12/18 18:28）**：标准通道 **`2.3s`** / 旗舰通道 **`2.1s`** / 总网关 **`2.2s`**（**中位数 Median**） | 官网近期真实请求中位数（不分地区、无 P95/均值）；3h 窗口暗绿代表无样本 | 标准通道 **`192 tok/s`** · 旗舰 **`205 tok/s`** · 钱包 **`189 tok/s`** | `Dec 17 23:53–Dec 18 01:49 UTC`（1h55m）刚发生 `DS V4.1 Flash 1017/1214` 高并发不可用事件；另有多次 `503` 短时波动 |
| **[CommandCode](./coding-plans.md#25-commandcodecommandcodeai激进低价--充值结转-3563--32--c-级观察)** | 订阅通道（官方自报+社区） | [官方 06/25 公告](https://commandcode.ai/blog/usage-limits-doubled-and-models-run-5x-to-8x-faster)自报扩容后 **`P50 = 965ms`**（原 `5s`）；但[社区反馈](./coding-plans.md#L182)下午延迟可达 **`10–40s`** | 官方公告为半年前自报，无近期第三方独立复测 | 公告称多数模型提速 `5×–8×` | 下午高峰卡顿反馈多，且存在缓存失效暴扣与 `/internal/usage` 统计不同步问题 |
| **[CheapestInference](./coding-plans.md)** | 订阅（第三方参考点） | **`1400 ms` (`1.4s`)**（Tokenmeter 标 `unconfirmed`） | Tokenmeter 常规负载参考点（2026-12-08，`Kimi K3.1 Pro`），非实时基准/SLA | **`88 tok/s`**（参考） | 参考可用率 `99.5%` |
| **[Ollama Cloud](./coding-plans.md)** | 订阅通道（社区） | **`🔍 无公开 TTFT`** | Reddit `r/ollama`（2026-04-15），美/欧/印多时区实测 | 高峰低谷：`GLM 5: 11` / `5.1: 8` / `Qwen 3.5: 14` / `M2.7: 22 tok/s`（非高峰 `GLM-5.1` 可达 `70+`） | 高峰每小时最多 `50` 次超时；`gpt-oss-120b` 生成 `1–2k tokens` 需 `10–30s` |
| **[Synthetic](./coding-plans.md)** | 订阅通道（社区定性） | **`🔍 无公开 TTFT`** | Reddit `r/vibecoding` / `r/ZaiGLM`（2026-01） | 未见定量实测 | 社区普遍反馈明显快于同期 z.ai GLM Coding Plan，并行 5h/500 请求无限流 |
| **[Qoder Intl](./coding-plans.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 官方论坛见个别账号（2026-11-19）全模型长期卡队列（疑似风控） |
| **[Atlas Cloud](./coding-plans.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见公开排队定量反馈 |
| **[Kilo Pass](./coding-plans.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开订阅实测 | 未见公开排队定量反馈 |
| **[CodingPass](./coding-plans.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 官网声明记录 `latency` 日志，但未对外公开聚合延迟页 |

---

## 二、国内主力订阅（9 家）

| 平台 | 口径属性 | TTFT（首字延迟） | 统计维度 / 地区 / 时段 | TPS（生成速度） | 排队 / 稳定性反馈 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[智谱 GLM Coding Plan](./ide-and-domestic.md)** | 订阅通道（社区） | **`🔍 无公开 TTFT`**（社区指出部分慢响应实为首字延迟卡顿） | 美德州 `r/ZaiGLM`（2026-01）& 国内 `V2EX`（2026-03） | 官网宣称高峰 `≥70 tok/s`，海外 Max 用户非高峰实测 **`10 tok/s`** | 高峰与非高峰均曾出现频繁超时断连（官方归因算力瓶颈与 DDoS） |
| **[小米 MiMo Token Plan](./ide-and-domestic.md)** | 模型/引擎公告 | **`🔍 无公开 TTFT`** | 官方与 TileRT 联调（2026-09-23） | `1T` 模型输出突破 **`1000 tok/s`**（吞吐指标，非 TTFT） | 未见 Coding 订阅通道独立排队数据 |
| **[华为云码道 CodeArts](./ide-and-domestic.md)** | 订阅通道（官方 FAQ） | **`🔍 无公开 TTFT`** | 官方 FAQ（2026-07-30） | 未见公开实测 | 官方明确提示高峰队列满时会拒绝请求（“当前模型请求量较大，目前排队的队列已满”） |
| **[阿里云百炼 Token Plan](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开订阅实测 | 未见公开量化排队数据 |
| **[字节·方舟 Agent Plan](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见公开量化排队数据 |
| **[腾讯云 Token Plan](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见公开量化排队数据 |
| **[阶跃星辰 Step Plan](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见定量实测 |
| **[Kimi Code](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见定量实测 |
| **[MiniMax M Plan](./ide-and-domestic.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 未见定量实测 |

---

## 三、按量 API 对照基准（禁止直接套用订阅池）

> 下表为第三方基准站针对**标准按量 API / 推理模型端到端**测得，仅供判断模型本身或按量通道延迟量级，**不代表各家 Coding Plan 订阅队列的真实 TTFT**。

| 来源 | 模型 / 厂商 | 指标口径 | 参考数值 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| **Artificial Analysis** | `DeepSeek V4.1 Flash 1017 (Max)` | 首个可见答案 token（含思考） / 输出速度 | **`28.02s`** / **`235 tok/s`** | 29 家供应商综合；非推理首包时间 |
| **Tokenmeter**（12/08） | `Cerebras Inference` | Reference TTFT | **`530 ms`** | 常规负载参考点，非 SLA |
| **Tokenmeter**（12/08） | `OpenAI GPT-6.2 (astra/sol)` | Reference TTFT | **`850 ms`** | 同上 |
| **Tokenmeter**（12/08） | `Google Vertex AI` | Reference TTFT | **`900 ms`** | 同上 |
| **Tokenmeter**（12/08） | `Together AI (DS V4.1 Flash)` | Reference TTFT | **`1290 ms`** | 同上 |
| **Tokenmeter**（12/08） | `Anthropic` | Reference TTFT | **`1300 ms`** | 同上 |
