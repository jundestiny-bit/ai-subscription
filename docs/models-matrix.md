# 📊 主流 Coding Plan 全量模型价目与额度对照表

![Snapshot](https://img.shields.io/badge/数据复核-2026--12--24-blue?style=flat-square)
![Coverage](https://img.shields.io/badge/对照平台-6%20大主流-10b981?style=flat-square)

> **快速跳转**：[↩ 返回首页](../README.md) · [💎 套餐详表](./coding-plans.md) · [🔥 热门模型横向对照](#-热门模型跨-6-家平台横向对照表) · [🔍 DS 4.1 Flash 版本矩阵](#-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-16) · [1. OpenCode Go (34款)](#opencode-go-current) · [2. CodingPass (33款)](#2-codingpass33-款全量额度与-5h-上限表) · [3. Atlas Cloud (17款)](#3-atlas-cloud17-款纯开源全量-token-倍率表) · [4. OpenDesign (15款 + 旗舰快照)](#4-opendesign15-款-coding--旗舰快照分档额度表) · [5. OpenKodo (46款 · ⚠️ 42)](../openkodo-models.md) · [6. Ollama Cloud (26款)](#6-ollama-cloud26-款云端模型全量单价表含-off-peak-半价)

> [!NOTE]
> **12/24 定向复核**：下方 OpenCode Go 表以当天的 34 款现行套餐模型为准；CodingPass 的 Sonnet 5.6 对照价卡与日志，未验证账号授权。
>
> **12/23 定向复核**：补 OpenDesign Router Eco 1214 独立 API 模型卡，订阅额度和其他平台表格保留各段采集日期；12/22 CodingPass 矩阵按当时目录与额度表更新。
>
> 本页于 **2026-12-16** 定向复核 `1214` 版本与订阅权益，其余表格保留采集日期。OpenKodo [公开接口](../openkodo-models.md)从 `12/15` 的 `47` 款经 `46` 款实时降至 **`45` 款**（移除 `FlashX` 与 `Muse Ember 1.1`），不与前一日[公开目录](https://openkodo.ai/models)的 `39` 款混算。
>
> **OpenKodo Ultra**：[官网](https://openkodo.ai/pricing)曾列 `$500/月` 档，与 Max [停止公开新购](https://openkodo.ai/announcements/plan-upgrade-2026-12)，有效订户可续订，含到期后 7 天宽限。按 `12/14` 快照，仅用一种模型时，Flash 1017 / Hunyuan 4 Flash、Flash Eco、GLM-5.3 的月上限分别为 Max 的 `5× / 2× / 3.5×`；[共用套餐额度](../openkodo-models.md)，并非所有模型均为 `5×`。

---

## 🔥 热门模型跨 6 家平台横向对照表

> 以各平台 **$10–$30 入门/主力档** 为基准，对比同一模型在不同订阅中的真实可用额度或计费倍率：

| 热门模型 | OpenDesign<br/>(Go `$10` / Plus `$20`) | OpenCode Go<br/>(Go `$10` / Plus `$40`) | Ollama Cloud<br/>(Pro `$20`含`$60`池 · `3.3` 折) | OpenKodo（🚫 **不推荐购买**）<br/>(Go `$9.9` / Pro `$19.9` · 硬限额) | CodingPass<br/>(Go 首月 `$10` / Plus 限时 `$30`) | Atlas Cloud<br/>(倍率 In/Out) | 横向结论 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DeepSeek V4.1 Flash** | **`1214`·标准直连**<br/>[限时月等效 **`$140 / $190`**](https://open-design.ai/zh/pricing/)；Eco `$220 / $290`（版本待核） | **`1214`·精度待核**<br/>标准 `$100 / $200`；Fast `$20 / $80`（`/console/go` 已正式展示为 **`1214 New`**，接口 `38` ID） | **`1017`+`1214`·云端部署精度待核**<br/>`$0.30/$1.20`（`Off-Peak` `$0.15/$0.60`） | **`1017` + `1214`·精度待核**<br/>Go / Pro `$120 / $250`（Go 5h / 7 天 `$18 / $36`）；Eco `$20 / $40` | **`1017`** *(静态页)* / `后端待测`<br/>`$40` / `$125`（5h: `2,260`/`17,700`） | **`1017`** *(Provider)* / `未标(ID)`<br/>`0.500 / 1.980` | **OpenCode Go / OpenDesign / Ollama / OpenKodo 已上线 `1214`**；CodingPass / Atlas 静态页仍标 `1017`（后端待实测） |
| **DeepSeek V4 Pro** | 次档 `$60` / `$80` | `$15` / `$60`（5h: `1,040` / `4,180`） | `$1.32/$3.96`（`Off-Peak` 半价 `$0.66/$1.98`，计入 `$60` 池） | 单用月上限：Go `$15` / Pro `$30` | ❌ 未收录 | `2.180 / 6.530`（省 50%） | **OpenDesign / OpenCode Go / Ollama Cloud** |
| **GLM-5.3** | ❌ 未收录（仅 Flash） | **`$200` / `$400`**（5h: `2,640` / `5,280`） | **`GLM-5.4` & `5.3`** 均 `$1.40/$4.40`（`3.3` 折后等效 `$0.47/$1.47`） | 单用月上限：Go `$75` / Pro `$150` | ❌ 未收录 | ❌ 仅至 GLM-5.2 | **OpenCode Go**（`$200` 池极稳）· **Ollama Cloud**（含 `5.4` + ZDR） |
| **GLM-5.3-Flash** | 次档 `$60` / `$80` | `$60` / `$180`（5h: `6,320` / `18,900`） | `$0.15/$0.50`（等效 `$0.05/$0.17`） | 单用月上限：Go `$90` / Pro `$180` | `$40` / `$125`（5h: `1,690` / `5,270`） | `0.400 / 3.960`（省 20%） | **OpenCode Go / OpenDesign / Ollama** |
| **Kimi K2.7 Code** | 次档 `$60` / `$80` | ❌ 12/03 已移除 | `$0.95/$4.00`（等效 `$0.32/$1.33`） | ❌ 12/01 已下架 | `$40` / `$125`（5h: `262` / `819`） | `1.720 / 7.260`（省 45%） | **OpenDesign / Atlas Cloud / Ollama** |
| **Kimi K3.1 Pro** | 旗舰池（Plus `$20` 起） | `$60` / `$120`（5h: `588` / `1,180`） | `$2.00/$10.00`（等效 `$0.67/$3.33`） | ❌ 12/01 已下架 | Plus `$125` / Pro `$300`（5h: `585` / `1,400`） | ❌ 未收录 | 轻度选 **OpenCode Go**，重度选 **CodingPass** |
| **Claude Opus 5.5** | 旗舰池（Plus `$20` / Pro `$120`） | ❌ 未收录 | ❌ 纯开源（无 Claude） | Go 未列；Pro `$40` | Plus `$200`（5h: `570` · Go 锁死不可用 · 4并发） | ❌ 未收录 | **CodingPass Plus（`$200` 池）**；OpenKodo Pro 仅 `$40` 远不如前者 |
| **Claude Sonnet 5.5** | 旗舰池（Plus `$20` / Pro `$120`） | ❌ 未收录 | ❌ 纯开源（无 Claude） | Go 未列；Pro `$50` | Go `$60` / Plus `$200`（5h: `342` / `1,140`） | ❌ 未收录 | **CodingPass**（Go `$60`/Plus `$200`）；OpenKodo Pro `$50` |
| **Claude Haiku 5.5** | 小档 `$15` / `$20`（Go 可用） | `$15` / `$60`（5h: `3,850` / `15,400`） | ❌ 纯开源（无 Claude） | ⚠️ `12/07` 回架即带 **`4.69×` 暗倍率**（`$0.47/$2.34`）；Go `$25`/Pro `$50` | Go `$60` / Plus `$200`（5h: `5,180` / `17,300`） | ❌ 未收录 | **CodingPass**（`$60` 池）· **OpenDesign Go** · **OpenCode Go** |
| **GPT-6.2 Sol / Astra** | 旗舰池含 `GPT-6.2 Astra / Sol` | ❌ 仅 `GPT-5.6 / 6 Luna` | ❌ 仅 `gpt-oss:120b/20b` | Go 未列；Pro Sol `$60` / Astra `$45`；历史实扣异常见[附录](../openkodo-models.md) | Sol Plus `$200` · Astra Pro `$500` | ❌ 未收录 | **OpenDesign / CodingPass**（OpenKodo 套餐档位与实扣需分开核对） |

---

<a id="-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-14"></a>
<a id="-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-15"></a>

## 🔍 DeepSeek V4.1 Flash 版本快照（`1017` vs `1214`）与部署精度专项对照（2026-12-16）

> **背景实证**：DeepSeek 官方于 **2026-12-14** 发布 **`DeepSeek-V4.1-Flash-1214`**（NVIDIA GPU 与华为昇腾 950DT 联合训练），官方网页端与 API（`deepseek-flash`）已同步切至 `1214`。**2026-12-16** 复核：同一厂商的标准、Fast、Eco、免费版和原厂直供可走不同路由。仅按官方公告、明确版本的模型卡或接口字段标记，不用无日期别名推断迁移。

### 海外订阅（17 项路由）

| 平台 | 版本快照 | 部署与精度属性 | 实证依据与关键说明 |
| :--- | :---: | :---: | :--- |
| **OpenDesign（主力 `V4.1 Flash`）** | **`1214`** *(12/15 实采)* | **官方原厂直连**（无量化） | [模型页](https://go.open-design.ai/models/deepseek-v4-1-flash/) `12/15` 实采已含 `1214`（无 `1017`）；[FAQ](https://open-design.ai/help/faq/) 声明 `Routes directly to the official API` 无量化；[12/16 标准 `1214` 限时 `0.42×`](https://open-design.ai/model-credits/) |
| **OpenDesign（订阅 `Eco` 档）** | `版本待核` | **低优先级，具体上游待核** | [FAQ](https://open-design.ai/help/faq/)称不量化；[模型页](https://go.open-design.ai/models/deepseek-v4-1-flash-eco/)列多路由与故障切换。[官方称 Eco 是下一步](https://x.com/OpenDesignHQ/status/2132536131841671541)，不能从标准版推断 Eco 已升 `1214` |
| **OpenDesign Router（独立 API `Eco 1214`）** | **`deepseek-v4.1-flash-eco-1214`**（12/23 模型卡） | 上游与实扣待测 | [独立模型卡](https://router.open-design.ai/models/deepseek-v4-1-flash-eco-1214/) 每百万未缓存输入 / 缓存读取 / 输出 `$0.30 / $0.006 / $1.20`；[标准 1214](https://router.open-design.ai/models/deepseek-v4-1-flash-1214/) `$0.06 / $0.0012 / $0.24`；[未标版本 Eco](https://router.open-design.ai/models/deepseek-v4-1-flash-eco/) `$0.105 / $0.0021 / $0.42`。不证明套餐 Eco 迁移或倍率改变 |
| **OpenCode Go** | **`1214`**（标准 / Fast） | **精度待核** | [标准](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash.toml)与 [Fast](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash-fast.toml) 均标 `1214`；[接口](https://opencode.ai/inference/go/v1/models)显示两条路由的 Go 单用月等效为 `$100 / $20`。Console、Ultra Fast 和免费路由分开核对 |
| **CodingPass** | **`1214`** *(12/18 公告)* | **未知(待核)** | [12/18 changelog](https://codingpass.ai/changelog) 确认 Go/Plus/Pro/Team 全档 `deepseek-v4.1-flash` 已升至 **`1214` checkpoint**，无需改客户端 ID |
| **Atlas Cloud** | **`1017`** *(Provider)* / `未标(Coding)` | **未知(待核)** | [zh/providers/deepseek-ai](https://www.atlascloud.ai/zh/providers/deepseek-ai) `12/16` 浏览器实测仍列 `1017` 与无日期 `DeepSeek V4.1 Flash`（未见 `1214`）；`/zh/coding-plan` 为 `deepseek-ai/deepseek-v4.1-flash` |
| **Ollama Cloud** | **`1017` + `1214`** *(12/15 实采)* | **云端部署精度待核** | [模型库](https://ollama.com/library/deepseek-v4.1-flash) `12/15` 实采已新增 `1214-cloud` 标签，与 `1017-cloud` 并存；本地 MXFP8 标签不证明云端精度 |
| **OpenKodo（`1214` / `1017` / `economy`）** | **`1017` + `1214`** | **精度待核** | [新规](https://openkodo.ai/announcements/plan-upgrade-2026-12)两版各自单用时 Lite / Go / Pro 月上限 `$60 / $120 / $250`，混用按比例共享。[隐私表](https://openkodo.ai/docs/privacy)列两版的请求与响应内容均为平台、上游各留存 0 天，不用于训练；属官方声明，未独立核验实际路由。`economy` 未标日期，另见[接口与实测](../openkodo-models.md) |
| **Kilo Pass** | `1017` / **`1214`（目录）** | **未知(待核)** | [kilo.ai/models](https://kilo.ai/models) 浏览器实测已列 **`DeepSeek V4.1 Flash 1214 (new)`**（[1214](https://kilo.ai/models/deepseek-deepseek-v4-1-flash-1214)）与 `1017`；无独立赠额或旧 ID 自动迁移依据 |
| **Synthetic** | **`1017` + `1214`*(Beta)*** *(12/15 浏览器实测)* | **未知(待核)** | [synthetic.new/pricing/models](https://synthetic.new/pricing/models) 真实浏览器实测已列 **`deepseek-ai/DeepSeek-V4.1-Flash-1214` (Beta)** 与 `1017` |
| **NanoGPT Pro** | **`1017` + `1214`** *(12/15 实采)* | **未知(待核)** | [模型页](https://nano-gpt.com/models/text/deepseek/deepseek-v4.1-flash-1017) `12/15` 实采已出现 `1214`（9 处）与 `1017`（160 处）并存；多上游自动路由；[1214 按量价](https://nano-gpt.com/models/text/deepseek/deepseek-v4-1-flash-1214)输入 / 缓存 / 输出 `$0.15 / $0.003 / $0.60` 每百万，Pro 周池待核 |
| **FreeBuff** *(⚠️ 避坑)* | **`1017`** | **量化降本（可能 `Q8_0`）** | [官方博客](https://freebuff.com/perspectives/free-coding-agents-give-strong-models-not-weak-ones)标 `1017`；[GitHub](https://github.com/CodebuffAI/freebuff) 明示 `may serve from a quantized (Q8_0) build` |
| **FreeMilk** *(⚠️ 避坑)* | **`1214`** *(12/15 官网实采)* | **未知(待核)** *(无 ZDR·商业授权训练)* | [www.freemilk.ai](https://www.freemilk.ai) `12/15` 实采含 `1214`（6 处 `1214`、`0` 处 `1017`）；无 ZDR 且 Coding Sessions 默认对外商业授权训练 |
| **dl.new** | **`1017`** | **未知(待核)** | [接入文档](https://dl.new/cline) `12/15` 实采仍指定 `deepseek/deepseek-v4.1-flash-1017` |
| **Zro · MoonMath** | **`1214`** *(12/15 实采)* | **自建 / 原生 FP8** | [pricing 页](https://zro.moonmath.ai/pricing) `12/15` 实采已切至 **`1214`**（10 处 `1214`、`0` 处 `1017`） |
| **NVIDIA NIM** | **`1017`** | **官方/自部署参考容器（SGLang NIM）** | [NIM 文档](https://docs.nvidia.com/nim/large-language-models/2.1.4/get-started/advanced/get-started-deepseek-v4-1-flash-1017)提供 `1017` 容器配方与免费原型接口（~40 RPM） |
| **CommandCode** | **`1214`**（标准模型卡） | **精度待核** | [模型卡](https://commandcode.ai/models/deepseek-v4-1-flash-1214)标 `1214`，沿用 `deepseek/deepseek-v4.1-flash`，不外推至 [Ultrafast](https://commandcode.ai/models/deepseek-v4-1-flash-ultrafast) 或所有账户 |
| **[ClinePass（已停售）](./coding-plans.md#clinepass-archive)** | `1017` + `未标(ID)` | **精度待核** | 存量至 `2027-01-15`。原[官方文档](https://docs.cline.bot/getting-started/clinepass)并列 `cline-pass/deepseek-v4.1-flash-1017` 和无后缀 `cline-pass/deepseek-v4.1-flash`，未确认后者为 `1214` |

### 国内订阅（13 项路由）

| 平台 | 版本快照 | 部署与精度属性 | 实证依据与关键说明 |
| :--- | :---: | :---: | :--- |
| **阿里云百炼 Token Plan** | **`1017` + `1214`** | **云厂商托管** | [12/15 更新](https://help.aliyun.com/zh/model-studio/token-plan-product-updates)新增独立 `deepseek-v4.1-flash-1214`；[个人](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview)与[团队](https://help.aliyun.com/zh/model-studio/token-plan-team-overview)均列 `22:00–次日 08:00`（北京）限时 5 折 Credits，不套用按量 API 时段 |
| **腾讯云（托管版）** | **`1017` + `1214`** | **云厂商托管** | [个人通用版活动](https://cloud.tencent.com/document/product/1823/140042)：托管 `1017` 和 `1214` 分别独立计价，3 折分别至 `12/16 12:00`、`12/31 12:00`（北京） |
| **腾讯云（原厂直供 `deepseek/deepseek-flash`）** | **`1214`** | **官方原厂直连** | [模型列表](https://cloud.tencent.com/document/product/1823/130051)与[套餐积分表](https://cloud.tencent.com/document/product/1823/133811)现均标 `1214`，不适用托管版 3 折 |
| **MiniMax M Plan** | **`1214`** | **自部署，官方称完整原版权重** | [MiniMax](https://x.com/MiniMax_AI/status/2132779897022206190) 和 [MiniMax Code](https://x.com/MiniMax_Code/status/2132718605339136248)宣布自建集群部署、全订阅档可用。不据此推定旧 ID 切换时间或具体推理精度 |
| **火山引擎方舟（标准 / `economy`）** | **`1017`** *(标准)* / `economy` | **自建 / 云厂商托管** | [活动页](https://www.volcengine.com/activity/codingplan)明示 `DeepSeek-V4.1-Flash-1017`（3 折）及 `economy`（5 折降本通道） |
| **华为云 MaaS 个人版** | **`1017`** | **自建 / 昇腾算力托管** | [模型列表](https://support.huaweicloud.com/model-list-maas/model_list_0001.html)（12/10）明示 `DeepSeek-V4.1-Flash-1017` |
| **PPIO 派欧云** | **`1017` + `1214`** *(平台已跟进)* | **自建 / 分布式算力托管** | `12/15` 联网显示 PPIO 已同步跟进 `1214`；原 [模型页](https://ppio.com/model/deepseek/deepseek-v4.1-flash)仍列 `1017` |
| **七牛云 Token Plan** | **`1017` + `1214`** *(12/15 实采)* | **未知(待核)** *(聚合托管)* | [模型详情](https://www.qiniu.com/ai/model/deepseek/deepseek-v4.1-flash-1017) `12/15` 实采已出现 `1214` 引用（与 `1017` 并存），精度未披露 |
| **百度千帆 Token Plan** | `1017`（历史）/ **`1214`（API V2）** | **云厂商托管** | [12/07 指南](https://cloud.baidu.com/article/12528052)为 `1017`；[12/15 公告](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)列 `1214` 文本生成 API V2，未据此确认 Token Plan 已切换 |
| **天翼云·星辰 TokenHub** | **`1017`** *(12/15 文档实采)* | **自建 / 云厂商托管** | [天翼云文档](https://www.ctyun.cn/document/11061839/11095143) `12/15` 实采已明确含 `1017`（3 处），未见 `1214` |
| **联通云·元景 / 星罗** | `版本未标(待核)` | **未知(待核)** | [官网](https://www.cucloud.cn/product/tokenplan.html)未披露 `DeepSeek V4.1 Flash` 日期快照与推理精度 |
| **科大讯飞·讯飞星辰** | `版本未标(待核)` | **未知(待核)** | [文档](https://www.xfyun.cn/doc/spark/CodingPlan.html)未公布外部 DeepSeek 版本快照与精度 |
| **魔搭社区 ModelScope（魔粒）** | **`1017` + `1214`** *(12/15)* | **开源托管（含原版及社区量化）** | `DeepSeek-V4.1-Flash-1214` MIT 权重与 ModelScope API-Inference 已上线 `1214`（旧免费路由仍保留 `1017`） |

---

<a id="1-opencode-go30-款实采目录全量额度矩阵"></a>

<a id="1-opencode-go31-款实采目录全量额度矩阵"></a>
<a id="opencode-go-current"></a>

## 1. OpenCode Go（34 款实采目录）全量额度矩阵

> 数据源：[OpenCode Go 官网套餐表](https://opencode.ai/console/go)（2026-12-24 英文页复核，以套餐表而非 `/models` 端点返回条目为准）。Go `$10/月`、Go Plus `$40/月`；同档模型扣共享用量，表中美元数是仅用该模型时的等效上限，不是每款独立余额或统一 `$60` 月池。**5h = 月 20%，周 = 月 50%**；5h 请求数为估算；免费模型的 `∞` 不代表不限速，另有每日请求、客户端及模型限制。

| # | 模型 | Go 5h 估算请求 | Go Plus 5h 估算请求 | Go 月上限 | Go Plus 月上限 | 备注 |
| :---: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `Kimi K3` | 98 | 392 | $15 | $60 | — |
| 2 | `GLM-5.3 Fast` | 105 | 418 | $20 | $80 | — |
| 3 | `Kimi K3.1 Pro Fast` | 117 | 468 | $20 | $80 | — |
| 4 | `Gemini 4 Argon` | 142 | 566 | $15 | $60 | — |
| 5 | `Qwen3.8 Max` | 162 | 647 | $15 | $60 | — |
| 6 | `Grok 4.7` | 169 | 676 | $15 | $60 | 限区 |
| 7 | `GLM-5.4` | 198 | 792 | $15 | $60 | — |
| 8 | `Step 5` | 426 | 1,700 | $15 | $60 | — |
| 9 | `Qwen4 Max` | 463 | 1,850 | $15 | $60 | — |
| 10 | `Kimi K3.1 Pro` | 588 | 1,180 | $60 | $120 | — |
| 11 | `MiniMax M4` | 790 | 3,160 | $15 | $60 | — |
| 12 | `DeepSeek V4 Pro` | 1,040 | 4,180 | $15 | $60 | — |
| 13 | `GPT-5.6 Luna` | 2,050 | 8,200 | $15 | $60 | — |
| 14 | `GLM-5.3` | 2,640 | 5,280 | $200 | $400 | — |
| 15 | `Kimi K3.2 Flash` | 2,650 | 10,600 | $15 | $60 | — |
| 16 | `Hy4` | 2,710 | 10,800 | $60 | $240 | — |
| 17 | `MiniMax-M3` | 3,210 | 9,620 | $60 | $180 | — |
| 18 | `MiMo-V2.6-Pro` | 3,260 | 13,000 | $15 | $60 | — |
| 19 | `Claude Haiku 5.5` | 3,850 | 15,400 | $15 | $60 | — |
| 20 | `MiniMax M3.1 Flash` | 3,880 | 15,500 | $20 | $80 | — |
| 21 | `GPT-6 Luna` | 4,230 | 16,900 | $15 | $60 | — |
| 22 | `DeepSeek V4.1 Flash 1214 Fast` | 4,300 | 17,200 | $20 | $80 | — |
| 23 | `Qwen3.7 Plus` | 4,310 | 12,900 | $60 | $180 | — |
| 24 | `Qwen3.8 Flash` | 5,400 | 16,200 | $30 | $90 | — |
| 25 | `GLM-5.3-Flash` | 6,320 | 18,900 | $60 | $180 | — |
| 26 | `SubQ Savant 1.4` | 7,020 | 28,100 | $30 | $120 | 限区；[不训练，留存 30 天；安全审查可更久](https://opencode.ai/docs/console/go/#privacy) |
| 27 | `SubQ Savant 1.5` | 7,020 | 28,100 | $30 | $120 | 限区；[不训练，留存 30 天；安全审查可更久](https://opencode.ai/docs/console/go/#privacy) |
| 28 | `LongCat-2.5` | 11,400 | 45,700 | $60 | $240 | — |
| 29 | `MiMo-V2.6-Flash` | 30,100 | 60,200 | $60 | $120 | — |
| 30 | `Muse Ember 1.1` | 41,200 | 165,000 | $60 | $240 | 限区 |
| 31 | `DeepSeek V4.1 Flash 1214` | 43,300 | 86,700 | $100 | $200 | — |
| 32 | `Hy4 flash` | 60,700 | 121,000 | $100 | $200 | — |
| 33 | `Beam Contributor` | ∞ | ∞ | ∞ | ∞ | 限区；限时 |
| 34 | `Iceman Contributor Free` | ∞ | ∞ | ∞ | ∞ | 限时 |

> **12/24 实时 API 差异**：[Go 接口](https://opencode.ai/inference/go/v1/models)现共 **`42` 条**。接口还含非聊天等条目，不能把 42 当作套餐表的模型数。相对 `12/16` 历史快照的主要变化：① **`step-5`**（`featured: true`、`zdr: true`）确认为 **`Go $15 / Plus $60 / Teams $20`**（部分中文页/旧缓存截图仍显 `$60`）；② 新增 **`kimi-k3.2-flash`**（`featured: true`、`zdr: true`）`Go $15 / Plus $60 / Teams $20`；③ 新增 **`subq-savant-1.5`**（`featured: true`）与降为 `featured: false` 的 **`subq-savant-1.4`**，接口均标 `Go $30 / Plus $120 / Teams $35`（`limited_regions: true`、`training: false`、`zdr: false`）；④ 新增 `featured: false` 的 **`glm-5.3-fast`** 与 **`kimi-k3.1-pro-fast`**，均为 `Go $20 / Plus $80 / Teams $25`（`zdr: true`）。
>
> **12/16 目录差异**：[Go 接口](https://opencode.ai/inference/go/v1/models)共 `38` 条，其中 `32` 条为聊天模型。与套餐表相比，额外的 `deepseek-v4.1-flash-fast` 标 `featured: false`。标准 / Fast 同为 `1214`，单用月等效（Go / Plus / Teams 每人）分别为 `$100 / $200 / $105` 和 `$20 / $80 / $25`。[共享比例与窗口](./coding-plans.md#22-opencode-console-goopencodeai最透明的额度矩阵-45)不能相加，未验证账号实扣。
>
> **12/24 免费入口更新**：[Console 免费目录](https://opencode.ai/docs/console/models/#free-models)将 Hy4.1 Flash Free 列为 `opencode/hy4-flash-free`（[目录源码](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode/models/hy4-flash-free.toml)说明 ID 保持不变），与 [Flash 1214 Free](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode/models/deepseek-v4.1-flash-free.toml)（200K 上下文 / 32K 输出）均为限时免费，文档列供应商零留存、不训练。[免费聊天只支持 OpenCode](https://opencode.ai/docs/console/api/inference/#authentication)，不算 Go 新额度，也不外推至付费同名路由。
---

<a id="2-codingpass28-款全量额度与-5h-上限表"></a>

## 2. CodingPass（33 款全量）额度与 5h 上限表

> [模型目录](https://codingpass.ai/models) · [额度表](https://codingpass.ai/usage-limits)（2026-12-22）。Go 首月 `$10`、次月 `$15`（年 `$150`）；Plus `$30`、Pro `$100`，常规价分别为 `$40/$110`（年 `$400/$1,100`）。[定价页](https://codingpass.ai/pricing) FAQ 称限时价在同档连续订阅时锁定，价卡却写之后按常规价；实际续费以结账确认和已有合同为准。 括号为共享 5 小时限额，不是请求数。

| # | 模型 | 模型 ID | 分组 | Go 月额度（5h） | Plus 月额度（5h） | Pro 月额度（5h） |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | `Claude Sonnet 5.5` | `claude-sonnet-5-5` | 旗舰 | `$60`（`$10`） | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 2 | `Claude Opus 5.5` | `claude-opus-5-5` | 旗舰 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 3 | `Claude Fable 5.2` | `claude-fable-5-2` | 旗舰 | — | — | `$500`（`$83.33`） |
| 4 | `GPT-6.2 Sol` | `gpt-6.2-sol` | 旗舰 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 5 | `GPT-6.2 Astra` | `gpt-6.2-astra` | 旗舰 | — | — | `$500`（`$83.33`） |
| 6 | `GPT-6.3 Astra` | `gpt-6.3-astra` | 旗舰 | — | — | `$500`（`$83.33`） |
| 7 | `Claude Haiku 5.5` | `claude-haiku-5-5` | 前沿 | `$60`（`$10`） | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 8 | `Claude Fable 5.1` | `claude-fable-5-1` | 前沿 | — | — | `$500`（`$83.33`） |
| 9 | `GPT-6 Luna` | `gpt-6-luna` | 前沿 | `$60`（`$10`） | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 10 | `GPT-6.1 Terra` | `gpt-6.1-terra` | 前沿 | `$60`（`$10`） | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 11 | `GPT-6.1 Sol` | `gpt-6.1-sol` | 前沿 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 12 | `GPT-6 Astra` | `gpt-6-astra` | 前沿 | — | — | `$500`（`$83.33`） |
| 13 | `Grok 4.7` | `grok-4.7` | 前沿 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 14 | `Gemini 4 Hydrogen` | `gemini-4-hydrogen` | 前沿 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 15 | `Gemini 4 Neon` | `gemini-4-neon` | 前沿 | — | — | `$500`（`$83.33`） |
| 16 | `Hy4` | `hy4` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 17 | `DeepSeek V4.1 Flash 1214` | `deepseek-v4.1-flash` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 18 | `Kimi K2.7 Code` | `kimi-k2.7-code` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 19 | `Kimi K3.1 Pro` | `kimi-k3.1-pro` | 开源 | — | `$125`（`$20.83`） | `$300`（`$50`） |
| 20 | `Kimi K3` | `kimi-k3` | 开源 | — | `$75`（`$12.50`） | `$180`（`$30`） |
| 21 | `GLM-5.3-Flash` | `glm-5.3-flash` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 22 | `GLM-5.3-FlashX` | `glm-5.3-flashx` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 23 | `Qwen3.8 Flash` | `qwen3.8-flash` | 开源 | `$24`（`$4`） | `$75`（`$12.50`） | `$180`（`$30`） |
| 24 | `MiniMax-M3` | `minimax-m3` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 25 | `MiMo-V2.6-Flash` | `mimo-v2.6-flash` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 26 | `GLM-5.4` | `glm-5.4` | 开源 | `$24`（`$4`） | `$75`（`$12.50`） | `$180`（`$30`） |
| 27 | `MiniMax-M4` | `minimax-m4` | 开源 | `$24`（`$4`） | `$75`（`$12.50`） | `$180`（`$30`） |
| 28 | `Qwen4 Max` | `qwen4-max` | 开源 | `$24`（`$4`） | `$75`（`$12.50`） | `$180`（`$30`） |
| 29 | `Claude Sonnet 5.6` | `claude-sonnet-5-6` | 旗舰 | `$60`（`$10`；价卡列 Go，[日志](https://codingpass.ai/changelog)仅列 Plus 起） | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 30 | `Claude Opus 5.6` | `claude-opus-5-6` | 旗舰 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 31 | `Gemini Helium` | `gemini-helium` | 前沿 | — | `$200`（`$33.33`） | `$500`（`$83.33`） |
| 32 | `Hy4 flash` | `hy4-flash` | 开源 | `$40`（`$6.66`） | `$125`（`$20.83`） | `$300`（`$50`） |
| 33 | `Muse Ember 1.1` | `muse-ember-1.1` | 目录列 Open-weight | `$60`（`$10`） | `$200`（`$33.33`） | `$500`（`$83.33`） |

> **历史与变更**：[官方 12/03 日志](https://codingpass.ai/changelog)明确 Gemini 3.8 Flash / Gemini 4 Argon / Gemini 4 Carbon 下线，Hydrogen 改为 Plus 起、Neon 仅 Pro。12/08 公告新增 GLM-5.4 / MiniMax-M4 / Qwen4 Max；既有 Qwen3.8 Flash 改列较低子上限。四款按月 / 周 / 5h 分别为 Go `$24/$24/$4`、Plus `$75/$75/$12.50`、Pro `$180/$180/$30`，并非新增赠额。 [12/12 公告](https://codingpass.ai/changelog)新增 GPT-6.3 Astra，个人仅 Pro 可用（月 / 周 / 5h 共享上限 `$500 / $250 / $83.33`）；团队套餐另计。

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

<a id="4-opendesign14-款-coding--22-款旗舰分档额度表"></a>

## 4. OpenDesign（15 款 Coding + 旗舰快照）分档额度表

> 数据源：[定价表](https://open-design.ai/zh/pricing/)与[帮助页](https://open-design.ai/help/billing/#when-do-credit-limits-reset)（2026-12-16 复核）。Go `$10`（纯 Coding）、Plus `$20`（Coding `$290` + 旗舰 `$20`）、Pro `$100`（Coding `$660` + 旗舰 `$120`）、Max `$200`（Coding `$1,110` + 旗舰 `$300`）。 [12/14 年终活动与 Ultra 三档](./coding-plans.md#21-opendesignopen-designai设计-agent--编码混合-39)另列，以下四档常规额度不含限时不限量权益。

### 4.1 Coding Plan（15 款，另列限时谷价与历史活动）

| 档级 | 模型名称 | 四档额度（Go / Plus / Pro / Max） |
| :--- | :--- | :--- |
| **Eco** | `DeepSeek V4.1 Flash Eco`（`0.27×`） | `$220 / $290 / $660 / $1,110`（Go / Plus 每 7 天 `$55 / $74`） |
| **主力** | [DeepSeek V4.1 Flash 1214](https://open-design.ai/model-credits/)（限时 `0.42×`） | 月等效 `$140 / $190 / $425 / $710`（Go 预估 173,333 次 / 7 天） |
| **限时谷价** | [同一款 1214](https://open-design.ai/zh/pricing/)（活动周） | 每周等效 `$71.43 / $95.24 / $214.29 / $357.14`，不另赠、不重置 |
| **次档** | `DeepSeek V4 Pro` · `Kimi K2.7 Code` · `GLM-5.3 Flash` · `MiniMax M3.1 Flash` · `Hunyuan 4 Flash` · `Hy4 Preview` · `DeepSeek V4 Flash` · `DeepSeek V4 Flash Vision Exp` | `$60 / $80 / $180 / $300` |
| **小档** | `MiMo V2.6 Pro` · `MiMo V2.6 Flash` · `Claude Haiku 5.5` · `GPT-6 Luna` | `$15 / $20 / $45 / $75` |
| **新增** | `MiniMax M4` | `$60 / $80 / $180 / $300` |
| **历史活动** | `DeepSeek V4.1 Flash Off-peak promo`（10/20 官宣当周活动，非现行费率） | 每周等效 `$60 / $80 / $180 / $300`，不另赠额度；Go 估算 291,200 次 / 7 天 |

> **口径差异**：帮助页仍按未标版本的标准 Flash `0.5×` 列 Go / Plus 每 7 天 `$30 / $40`；旧月等效 `$120 / $160 / $360 / $600` 不作 `1214` 现值。倍率表的谷价提示仍写 10 月，不能确认新活动起止，详见[套餐说明](./coding-plans.md#21-opendesignopen-designai设计-agent--编码混合-39)。

### 4.2 旗舰池（22 款，Plus 起可用）

> 下表保留 **12/05** 旗舰名单，不作现行总数。`12/16` 的 Coding 表已列 Hunyuan 4 Flash，不重复计数。Plus / Pro / Max 的 Coding 额度耗尽后会转用剩余旗舰额度，详见[官方说明](https://open-design.ai/help/billing/#when-do-credit-limits-reset)。

| 厂商系列 | 包含模型（Plus `$20` / Pro `$120` / Max `$300` 共享旗舰池） |
| :--- | :--- |
| **OpenAI** | `GPT-6 Astra` · `GPT-6 Sol` · `GPT-6.1 Terra` · `GPT-6.2 Astra` · `GPT-6.2 Sol` |
| **Anthropic** | `Claude Fable 5.2` · `Claude Fable 5.1` · `Claude Opus 5.5` · `Claude Sonnet 5.5` |
| **Google** | `Gemini 4 Neon` · `Gemini 4 Hydrogen` · `Gemini 4 Argon` · `Gemini 4 Carbon` · `Gemini 3.8 Flash` |
| **xAI / 国产旗舰** | `Grok 4.7` · `Kimi K3.1 Pro` · `Kimi K3` · `Muse Ember` · `Muse Spark 1.3` · `Muse Wonder` · `GLM-5.3 Flash-X` · `Hunyuan 4 Flash` |

---

## 6. Ollama Cloud（26 款云端模型全量单价表，含 Off-Peak 半价）

> 数据源：`https://ollama.com/pricing`（`2026-12-07 18:34` 官网实采）。`Pro $20/月`（年付 `$200`）含 **`$60` 月度额度**、`Max $100/月` 含 **`$300` 额度**、`Team $500/月` 含 **`$1,000` 共享额度**，均按以下单价以美元额度扣减（折算后相当于官网 PAYG 单价 **3.3 折**）；`Off-Peak` 时段为**工作日 UTC 12:00–18:00 以外 + 全周末**。

| 模型 ID | 输入 ($/1M) | 缓存输入 ($/1M) | 输出 ($/1M) | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| `beam` | `$0.125` | `$0.015` | `$0.40` | — |
| `clef` | `$0.24` | `-` | `-` | — |
| `deepseek-v4.1-flash` | `$0.30` | `$0.006` | `$1.20` | 谷时半价 `$0.15 / $0.003 / $0.60`；历史通用价不作 `1214-cloud` 实扣依据 |
| `deepseek-v4-pro` | `$1.32` | `$0.044` | `$3.96` | 谷时半价 `$0.66 / $0.022 / $1.98` |
| `ergo` | `$1.10` | `$0.033` | `$3.30` | Amazon Ergo 开源权重 MoE |
| `gemma4` | `$0.14` | `$0.05` | `$0.40` | — |
| `glm-5.4` | `$1.40` | `$0.26` | `$4.40` | — |
| `glm-5.3` | `$1.40` | `$0.26` | `$4.40` | — |
| `glm-5.3-flash` | `$0.15` | `$0.03` | `$0.50` | — |
| `glm-5.2` | `$1.40` | `$0.26` | `$4.40` | — |
| `gpt-oss:120b` | `$0.15` | `$0.014` | `$0.60` | — |
| `gpt-oss:20b` | `$0.07` | `$0.035` | `$0.30` | — |
| `hy4` | `$0.834` | `$0.042` | `$2.501` | — |
| `inkling-2-small` | `$0.30` | `$0.03` | `$1.00` | — |
| `kimi-k3.1-pro` | `$2.00` | `$0.20` | `$10.00` | — |
| `kimi-k3` | `$3.00` | `$0.30` | `$15.00` | — |
| `kimi-k2.7-code` | `$0.95` | `$0.19` | `$4.00` | — |
| `kimi-k2.6` | `$0.95` | `$0.16` | `$4.00` | — |
| `mimo-v2.6-flash` | `$0.14` | `$0.0028` | `$0.28` | — |
| `mimo-v2.6-pro` | `$0.435` | `$0.0036` | `$0.87` | — |
| `minimax-m3.1-flash` | `$0.15` | `$0.015` | `$0.60` | — |
| `minimax-m3` | `$0.60` | `$0.12` | `$2.40` | — |
| `mistral-large-4` | `$0.70` | `$0.07` | `$2.10` | — |
| `muse-spark-open` | `$1.25` | `$0.15` | `$4.25` | — |
| `nemotron-3-super` | `$0.015` | `$0.015` | `$0.60` | — |
| `nemotron-3-ultra` | `$0.10` | `$0.10` | `$3.00` | — |
