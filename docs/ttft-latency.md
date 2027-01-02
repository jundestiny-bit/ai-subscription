<div align="center">

# ⚡ 全量订阅 TTFT（首字延迟）与速度反馈速览

[![Last Reviewed](https://img.shields.io/badge/复核时间-2026--12--18%2018%3A45-2563eb?style=for-the-badge)](../changelog.md#2026-12-18-复核)
[![Scope](https://img.shields.io/badge/覆盖范围-全量%2055%20海外%20%2B%2023%20国内（含避坑%2F停售）-059669?style=for-the-badge)](#一海外双轨收录全量55-家)

[↩ 返回首页](../README.md) · [🌍 海外 57 家](#一海外双轨收录全量57-家) · [🇨🇳 国内 23+1 家](#二国内双轨收录全量231-家) · [📏 按量对照](#三按量-api-对照基准禁止直接套用订阅池)

</div>

> [!IMPORTANT]
> **为什么全库多数平台标 `🔍 无公开 TTFT`？**
> 1. **订阅池 ≠ 按量 API**：第三方跑分站（如 Artificial Analysis / ProviderBench / TrustedRouter / Tokenmeter）主要测按量标准接口，而 Coding Plan / Token Plan 常走独立限流或共享队列；两者延迟不能混用。
> 2. **TTFT ≠ TPS**：厂商或社区常报 `tok/s`（首字后的生成速度），不等同于用户等出第一个字的时间（TTFT）。
> 3. **网络与时段敏感**：海外订阅对中国直连用户的 TTFT 受跨境链路与高峰排队影响极强；**本页只收录有公开状态页、第三方实测或明确社区反馈的数据，无公开实测一律标 `🔍 无公开 TTFT`，不做估算或拼凑均值。**

---

## 一、海外双轨收录全量（57 家 = 54 在售 + 3 停售/归档）

### 1.1 有公开 TTFT / TPS / 排队定量或定性反馈（15 家）

| 平台 | 口径属性 | TTFT（首字延迟） | 统计维度 / 地区 / 时段 | TPS（生成速度） | 排队 / 故障 / 稳定性反馈 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[OpenCode Go](./coding-plans.md)** | 订阅通道 | Status 标称 `3.2s`；[Issue `#57403`](https://github.com/anomalyco/opencode/issues/57403) 实测 **`P50 = 6.7s` / `P95 = 51.8s`**（尾延迟可达 5 分钟）；`#57055` `401k` 热缓存 `4.1s–236.1s` | 社区用户日志（30 分钟 128 reqs），`deepseek-v4.1-flash` (`1017`) | 较官方 / CommandCode 慢约 `30%`（`v2.3.0` 起改为自首字起算） | 高峰/长上下文排队明显，约 `30%` 请求首字前卡 `~110s` 报 `unexpected EOF`，偶发 `503 / CF 524` |
| **[OpenDesign](./coding-plans.md)** | 订阅/网关实测 | 7 天多网关横评区间 **`1.95s – 12.8s`**（阅微堂摘要未拆出 OpenDesign 单行数值） | 阅微堂 7 天实测（2026-11-13），DeepSeek 套餐线路对比 | 中位 **`55 – 184 tok/s`** | 评测明确提示“快的线路反而不稳”（官方博客 `0.7s` 仅作概念示例，非 SLA） |
| **[OpenKodo](./coding-plans.md#openkodo-2026-12-26)** | 订阅通道（官方状态页） | **`api/public/status`（`01/02 18:54 CST`）**：**Max&Ultra 飙至 `10.6s`** / 标准 **`5.8s`** / 总网关 **`5.7s`** / Free **`1.2s`** / **钱包 `0.7s`** | 官网实时 API 中位数（不分地区、无 P95/均值） | 钱包 **`234 tok/s`** · 标准 **`227`** · 总网关 **`226`** · Max **`219`** · 免费 **`175`** | **`Jan 01 14:09–14:15 UTC`（`6m`）** 局部降级已恢复；**`Dec 25`（`6m`）** 降级；**`Dec 23`（`8h40m`）** `31+` 模型 `503` |
| **[Malibu Unlimited](./coding-plans.md#overseas-extended)** | 订阅通道（官方参考自测） | **`p50 = 2.28s` / `p95 = 3.55s`**（非实时，仅作参考） | [官网 `/unlimited`](https://malibu.tech/unlimited/) `12/17` 实测（`40` 次流式请求，`DS V4.1 Flash 1214`） | 中位 **`241 tok/s`** | `pre-1.0`；超 `8M` 加权单位/24h 降慢车道（`200k–400k units/hr`，可重试 `429`） |
| **[CommandCode](./coding-plans.md#25-commandcodecommandcodeai激进低价--充值结转-3563--32--c-级观察)** | 订阅通道（官方自报+社区） | [官方 06/25 公告](https://commandcode.ai/blog/usage-limits-doubled-and-models-run-5x-to-8x-faster)自报扩容后 **`P50 = 965ms`**（原 `5s`）；但[社区反馈](./coding-plans.md#L182)下午延迟可达 **`10–40s`** | 官方公告为半年前自报，无近期第三方独立复测 | 公告称多数模型提速 `5×–8×` | 下午高峰卡顿反馈多，且存在缓存失效暴扣与 `/internal/usage` 统计不同步问题 |
| **[CheapestInference](./coding-plans.md)** | 订阅（第三方参考点） | **`1400 ms` (`1.4s`)**（Tokenmeter 标 `unconfirmed`） | Tokenmeter 常规负载参考点（2026-12-08，`Kimi K3.1 Pro`），非实时基准/SLA | **`88 tok/s`**（参考） | 参考可用率 `99.5%` |
| **[CoralBricks](./coding-plans.md#七海外-ide--agent--多模型扩展订阅29-家并入轨道一)** | 网关实测（第三方） | [TrustedRouter](https://trustedrouter.com/leaderboard) **`1,277 ms` (`1.28s`)**（**仅 `1` 样本，证据极弱**；官方案例 `Gemma 4` 语音 `<80ms` 非通用订阅） | TrustedRouter（12/17 样本，可用率 `99.80%`） | **`28 tok/s`**（1 样本） | `$9.99` 套餐严格限制同时仅 `1` 并发请求 |
| **[Canopy Wave](./coding-plans.md#七海外-ide--agent--多模型扩展订阅29-家并入轨道一)** | 按量 API（官方压测博客） | **`P50 = 3.77s` / `P95 < 6.0s`**（`Kimi K2.5` 按量压测，**非 `$15.99` 降速包月池**） | [官方压测](https://canopywave.com/blog/canopy-wave-launches-kimi-k2-5)（30 并发×30 串行，2026-02-06） | Output **`533 tok/s`**（峰值 `756.65`） | 超高速额后无限低速队列未公布降速并发与延迟 |
| **[Chutes](./coding-plans.md#四海外新兴高性价比-coding--agent-订阅4-家在售--chutes-停售归档)** *(⚫ 停订阅)* | 按量 API（第三方榜单） | [ProviderBench](https://providerbench.ai/providers/chutes/) 20 款均值 **`2.44s`**（`DS 1214` **`4.08s`**）；[TrustedRouter](https://trustedrouter.com/leaderboard) **`10,416 ms`** | ProviderBench（19 款端点）；TrustedRouter（14 款/494 样本，可用率 `96.76%`） | **`60.9 tok/s`**（PB 均值） / **`31 tok/s`**（TR 3 样本） | 已取消 `$3/$10/$20` 月付订阅，仅存量按量对比参考 |
| **[OpenScale Unlimited](./coding-plans.md#七海外-ide--agent--多模型扩展订阅29-家并入轨道一)** | 按量 API（第三方对比） | **`🔍 无公开 TTFT`** | [Subconscious 对比文](https://www.subconscious.dev/compare/openscale-vs-boundless)（`DS V4.1 Flash`，2026-10-29） | **`200+ tok/s`**（Fast 档约 `2×`） | Lite 限 `2` 并发 Agent（超额排队降级） |
| **[Ollama Cloud](./coding-plans.md)** | 订阅通道（社区） | **`🔍 无公开 TTFT`** | Reddit `r/ollama`（2026-04-15），美/欧/印多时区实测 | 高峰低谷：`GLM 5: 11` / `5.1: 8` / `Qwen 3.5: 14` / `M2.7: 22 tok/s`（非高峰 `GLM-5.1` 可达 `70+`） | 高峰每小时最多 `50` 次超时；`gpt-oss-120b` 生成 `1–2k tokens` 需 `10–30s` |
| **[Synthetic](./coding-plans.md)** | 订阅通道（社区定性） | **`🔍 无公开 TTFT`** | Reddit `r/vibecoding` / `r/ZaiGLM`（2026-01） | 未见定量实测 | 社区普遍反馈明显快于同期 z.ai GLM Coding Plan，并行 5h/500 请求无限流 |
| **[Google Antigravity](./coding-plans.md#七海外-ide--agent--多模型扩展订阅29-家并入轨道一)** | 订阅通道（异常反馈） | **`🔍 无正常公开 TTFT`**（异常贴：**`1–5+ 分钟`**） | [Google AI 论坛](https://discuss.ai.google.dev/t/severe-ttft-latency-1-5-mins-on-paid-ultra-account-suspected-cluster-routing-entitlement-desync/201783)（2026-11-17，Ultra 异常单句卡顿） | 未见定量实测 | 疑似集群路由/权益失步个案，非正常基准 |
| **[NVIDIA NIM](./coding-plans.md#七海外-ide--agent--多模型扩展订阅29-家并入轨道一)** | 官方调优约束目标 | **`🔍 无公开实测 TTFT`**（调优约束目标 `mean TTFT ≤ 10s`） | [NVIDIA 开发者博客](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/)（2026-12-04） | 未披露免费 `~40 RPM` 实测 TPS | 仅限非生产原型 |
| **[Qoder Intl](./coding-plans.md)** | 订阅通道 | **`🔍 无公开 TTFT`** | — | 未见公开实测 | 官方论坛见个别账号（2026-11-19）全模型长期卡队列（疑似风控） |

### 1.2 暂无公开 TTFT 实测的海外平台（42 家）

| 状态 | 平台列表 | 核查说明 |
| :--- | :--- | :--- |
| **方法学限制（非流式）** | **Mistral Vibe** | AIMultiple 横评（2026-12-11）指出其 CLI 一次性输出整段回复，无流式首字 TTFT 可测 |
| **声明记录日志但未公开** | **CodingPass** | 官网 `about` 页注明记录 `latency` 日志，但未对外公开聚合延迟页 |
| **纯路由（取决于上游）** | **TokenRouter.io** | 仅 BYOK 零加价路由网关，不含模型推理，延迟完全取决于所接上游 |
| **在售无公开 TTFT（33 家）** | **Relace Scrips** *(有 `status.relace.ai`，无公开定量 TTFT)* · **HIPS** · **PGSGrove** *(有 `status.pgsgrove.com`，无量化 TTFT)* · **RouterPlus DeepSeek Pass** · **Regolo.AI** · **Alibaba Cloud Intl** · **GreenPT Coding** · **Oathbreaker AI** · **Vercel Token Pass** · **Fireworks Nexus** · **Atlas Cloud** · **Kilo Pass** · **Abacus.AI** · **Perch AI** · **NanoGPT Pro** · **Zed Pro** · **Standard Compute** · **Augment Code** · **OMP Pass** *(官网宣称自建 DS `400+ tok/s`，无独立 TTFT)* · **DevPass (LLM Gateway)** · **Warp** · **Poe Subscription** · **DeepRelay.ai** · **Plugsky** · **Cindy** · **UplinkSwitch** · **T3 Chat** · **Factory Droid** · **Flowith** · **Puter.js** · **Bolt.new** · **v0 by Vercel** · **TRAE International** | 全网公开检索均未见针对上述订阅池的可验证定量 TTFT / TPS 实测，统一标 **`🔍 无公开 TTFT`** |
| **⚠️ 避坑 / ⚫ 停售（6 家）** | **EastRouter** *(⚠️)* · **FreeMilk** *(⚠️)* · **FreeBuff** *(⚠️)* · **DeepAI** *(⚠️)* · **Charm Hyper** *(⚠️)* · **ClinePass** *(⚫ 停售)* | 公开检索无可靠量化 TTFT 数据（`ClinePass` 已于 `12/16` 停售新购） |

---

## 二、国内双轨收录全量（23 家 + TeleAI 限时包）

### 2.1 有社区/官方/榜单速度或排队反馈（5 家）

| 平台 | 口径属性 | TTFT（首字延迟） | 统计维度 / 地区 / 时段 | TPS（生成速度） | 排队 / 稳定性反馈 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[智谱 GLM Coding Plan](./ide-and-domestic.md)** | 订阅通道（社区） | **`🔍 无公开 TTFT`**（社区指出部分慢响应实为首字延迟卡顿） | 美德州 `r/ZaiGLM`（2026-01）& 国内 `V2EX`（2026-03） | 官网宣称高峰 `≥70 tok/s`，海外 Max 用户非高峰实测 **`10 tok/s`** | 高峰与非高峰均曾出现频繁超时断连（官方归因算力瓶颈与 DDoS） |
| **[魔搭社区 ModelScope](./ide-and-domestic.md)** | 社区网关实测贴 | **有实测贴但正文未加载数值**（[posts/440238](https://www.modelscope.cn/posts/440238) 拆分「思考首帧」与「正文首帧 TTFT」） | `AMD_Dev/LLM-Gateway` `glm-5.3-flash`，5 轮 73 次串行流式调用（2026-12-12） | 未在公开摘要展示 | `ego-browser` 实查原帖未返回正文数字，方法学具有参考价值 |
| **[小米 MiMo Token Plan](./ide-and-domestic.md)** | 模型/引擎公告 | **`🔍 无公开 TTFT`** | 官方与 TileRT 联调（2026-09-23） | `1T` 模型输出突破 **`1000 tok/s`**（吞吐指标，非 TTFT） | 未见 Coding 订阅通道独立排队数据 |
| **[七牛云 Token Plan](./ide-and-domestic.md)** | 行业评测榜单 | **`🔍 无公开 TTFT`** | [AIPerf 2026](https://www.ncsti.gov.cn/kjdt/kjrd/202611/t20261116_263637.html)（2026-11-16） | 入围 AIPerf 2026 Token 吞吐榜单前 5（未公开具体数值） | 缺个人订阅池独立 TTFT |
| **[华为云码道 CodeArts](./ide-and-domestic.md)** | 订阅通道（官方 FAQ） | **`🔍 无公开 TTFT`** | 官方 FAQ（2026-07-30） | 未见公开实测 | 官方明确提示高峰队列满时会拒绝请求（“当前模型请求量较大，目前排队的队列已满”） |

### 2.2 暂无公开 TTFT 实测的国内平台（19 家 = 18 常驻 + TeleAI 限时包）

**阿里云百炼 Token Plan** · **字节·方舟 Agent Plan** · **腾讯云 Token Plan** · **阶跃星辰 Step Plan** · **国家超算互联网 Token Plan** · **Kimi Code** · **MiniMax M Plan** · **火山引擎方舟 Coding Plan** · **PPIO 派欧云企业版** · **优云智算 Coding Plan** · **天翼云·星辰 TokenHub** · **百度千帆 Token Plan** · **摩尔线程 AI Coding Plan** · **联通云·元景 / 星罗** · **科大讯飞·讯飞星辰 Astron** · **华为云 MaaS 个人版** · **京东云 Token Plan** · **商汤科技·日日新 SenseNova** · **中国电信 TeleAI（限时包）**

> 以上国内平台截至 `2026-12-18` 公开检索均未发现针对各自 Coding/Token Plan 订阅通道的可验证定量 TTFT 数据，统一标 **`🔍 无公开 TTFT`**。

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
