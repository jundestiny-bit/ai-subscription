<div align="center">

# 🛡️ 订阅制活动时间线、选型指南与避坑档案

[![Last Reviewed](https://img.shields.io/badge/数据复核-2027--01--02-2563eb?style=for-the-badge)](../changelog.md#2027-01-02-复核)
[![Focus](https://img.shields.io/badge/专题-活动窗口%20%2F%20话术避坑%20%2F%20历史缩水-dc2626?style=for-the-badge)](#3-易误读话术避坑表)

[↩ 返回首页](../README.md) · [1. 活动时间线](#1-订阅制活动时间线) · [2. 横向选型](#2-按预算--场景横向选型) · [3. 话术避坑](#3-易误读话术避坑表) · [4. 待核清单](#4-订阅制待核清单) · [5. 历史缩水](#5-历史缩水与变更记录年付前必查)

</div>

> [!IMPORTANT]
> **12 月 / 1 月窗口与风控速报（截至 2027-01-02）**
> - **[ClinePass 已停售](./coding-plans.md#clinepass-archive)**：现有订阅和积分至 `2027-01-15`，请提前切换模型提供商或按需申请退款。
> - ⚠️ **避坑与计费提示**：完整最新 6 维排名见 [README.md](../README.md#overseas-plans) 与 [`data/scores.json`](../data/scores.json)；重点警示：`CommandCode` Terms 只保 `1:1`/不结转；`TRAE Intl / FreeMilk / FreeBuff / DeepAI / OpenKodo / Charm Hyper / TokenRouter` 入海外避坑；`京东云` 入国内避坑；`GPT-6.3 Astra` 在 **Copilot** 按原厂标价计费、在 **Grok Build** 扣 `Other Models` 预付点数池。
> - 🧰 **客户端更新**：**OpenCode v2.6.6（12/20）** 更新桌面会话侧栏、模型目录与终端/SDK；官方未宣布 Go 价格、额度或重置变化，不把客户端发布当作订阅扩容证据。
> - 🟢 **即将到期或生效（北京）**：**已过截止日（未见延期）**：`12/30` 方舟 `ds-v4.1-flash-economy` 5 折、`12/31` 千帆 `Mini ¥4.9` & 企业赠积分 / OpenCode `Jev 1.16` 5 折（API 已生效 `2×`）、`01/01 00:00` 百炼国内/国际新客 5 折（`article/1810132` 已证伪为用户投稿） · **进行中**：**`Relace Scrips` `$5→$125` 仍有货** · **`RouterPlus` 全三档仍暂停/候补** · **`2027-01-03 16:00` UplinkSwitch 新年充值 `+10%` 截止**（横幅写 `Jan 2`） · **`2027-01-04 08:00` Claude Code 假期双倍额度止** · `2027-01-04 15:59` Vercel `$10` 节日组合止 · **`2027-01-04` GreenPT 弃用 6 个旧模型 ID** · `2027-01-05` CommandCode `crux` 限免（`08:00`）/ **OpenDesign 日本区 4 天免卡体验 & 抽奖（`23:59 JST`）** / 方舟 `GLM-5.3` 停服（`14:00`） · `01/06 14:00` 方舟 `K2.8 Preview`/`DS V4 Flash` 停服 · **`01/07` 腾讯云下线 `Kimi K2.7 Code`** · **`01/08 12:00` 腾讯云 `1214`/`1017` 3 折及多款折扣止** · **`01/10` CoralBricks PAYG 充值翻倍** · **`2027-01-14` 千帆新客 5 折/首续 6 折** · **`2027-01-31` 智谱 `5.3-Flash` 5 折 / WorkBuddy `Hy4.1 flash` 限免 / Perplexity 订户免收 `DS V4.1 Flash` token 费** · **`2027-03-31` 腾讯云 `Hy4` 5 折**。
> - **永久升级 / 已结束（北京）**：**Perch AI** `DS 1214` 双倍与 `Muse Glimmer 1.5` 无限改为永久生效；已结束：`12/18` CodingPass 早鸟 · `12/21` 千帆双十二与方舟 M4 8 折 · `12/22 12:59` Perch AI 无限 `1214` · **`12/24 00:00` 腾讯 QClaw 停服** · **`12/28 07:45` OpenDesign 年终 4 折 · `09:00` ZCode 圣诞二轮 · `15:59` SubQ API 5 折**。

<details>
<summary><b>🔎 展开查看：已过期窗口归档与风控核验边界</b></summary>

- **已截止勿按旧价预算**：OpenCode Gemini 4 Argon 50% off（11/30 结束 / 官方未见）；Swarms Cloud（`12/02 PT`）；AppSumo（北京 `12/02 02:00`）；DeepAI `BLACKFRIDAY`（北京 `12/04 07:59`）；OpenDesign 黑五（北京 `12/05 00:00`）。
- **已解除待核**：Amazon Q 停售传闻已明确为分功能生命周期停用（IDE 插件 `2026-05-15` 停新注册），新用户承接方案为 **AWS Kiro / Cline**。

</details>

![海外在售方案六维评分，ClinePass 仅展示历史分，Chutes.ai 已移出评分](../assets/coding-plan-scores.svg)

---

## 1. 订阅制活动时间线

<a id="vercel-token-pass-budget"></a>

### Vercel Token Pass：$5 和 $20 分别能用多少？

Hobby 团队可单买，不必为 1214 升级 Pro。下表为完整账期**只使用该模型时的标价等值**，不是钱包余额或固定 token 数；两档都是按团队共享一个月池。

| 模型（共 9 个 ID，含别名） | Token Pass $5/月 | $5 档单用 5h 上限 | Plus $20/月 |
| :--- | ---: | ---: | ---: |
| GLM 5.3 | $100 | $20 | $200 |
| GLM 5.4 | $75 | $15 | $150 |
| DeepSeek V4.1 Flash（默认 / 1017 / 1214） | $50 | $10 | $100 |
| GLM 5.3 Flash、Kimi K3、Kimi K3.1 Pro、Amazon Ergo 1.0 | 各 $25 | 各 $5 | 各 $50 |

- **不能叠加**：例如 $5 档用 $25 的 DeepSeek 后已扣半池，单用 GLM 5.4 最多再用 $37.50，且仍受短窗余量限制。基础档固定 5h 窗为月池 20%，无有效窗口时由首个合资格请求启动；Plus 无 5h 窗。首笔费用与当期额度按剩余天数折算，未用额度不结转。DeepSeek 按错峰价全天扣，$100/$200 高峰等值是用原厂高峰价重估同一用量，不另送额度。[官方模型与等值表](https://vercel.com/docs/ai-gateway/token-pass#plans-and-multipliers) · [计费规则](https://vercel.com/docs/ai-gateway/token-pass/credits-and-billing)
- **GLM 5.4 用量估算**：[12/24 官宣](https://vercel.com/changelog/glm-5-4-from-z-ai-is-now-available-on-vercel-token-pass)与[计量表](https://vercel.com/docs/ai-gateway/token-pass#list-price)列每百万 tokens 输入 / 缓存读 / 输出为 `$1.20 / $0.22 / $4.00`。以 95% 输入、输入中 90% 缓存命中、5% 输出估算，不另计缓存写入，`$502.10/1B` 标价用量；$5 / $20 档单用理论约 `149M / 299M` tokens（零命中约 `56M / 112M`），$5 档单窗约 `29.9M`（零命中 `11.2M`）。
- **Kimi K3.2 Flash 不在 Pass**：[Gateway 上线](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)与 [Pass 名单](https://vercel.com/docs/ai-gateway/token-pass#featured-models-and-providers)是两回事。普通凭证从 AI Gateway 余额扣，不享 Pass ZDR；别把它和入选的 Kimi K3 / K3.1 Pro 混用。

- **预算硬上限**：标准密钥耗尽套餐或遇到故障可能回退到按量付费，备用服务商也不保证默认 ZDR。若必须停在套餐内，应使用仅限 Token Pass 的密钥；短窗耗尽返回 `429`，月池耗尽返回 `403`，不自动切换供应商。[路由与密钥说明](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing#token-pass-api-keys)
- **节日组合是两项订阅**：符合资格的新 Pro + Token Pass 团队首月 $10，保留两项则此后每月 $25（Pro $20 + 基础 Pass $5），另计适用税费、额外席位及超额用量。Pro 的 $20 基础设施额度不能支付 AI Gateway；组合不叠加第二份模型池。已付费 Pro 团队、已有 Pass 的 Hobby 团队不适用；每位用户限一次，截止北京时间 **2027-01-04 15:59**。[活动公告](https://vercel.com/changelog/holiday-bundle-10-for-pro-and-token-pass) · [资格与续费细则](https://vercel.com/docs/plans/pro-plan/holiday-bundle)

### 🟢 12 月仍有效 / 即将截止窗口

| 日期（2026） | 平台 | 事件与条款 |
| :--- | :--- | :--- |
| **至 2027/01/03 02:00（北京）** | **ChatGPT Skydive 节日试用** | 符合资格的 Plus（EEA、英国、瑞士以外）和 Business Standard 席位（Business 支持地区）分批开放；桌面端首次使用后每 7 天最多 60 分钟，限 Default 速度，与 Codex 额度独立。Mac 需 macOS 26+；到期不升级就失去试用，不改变原套餐。[官方说明](https://help.openai.com/en/articles/20001753-skydive-holiday-promo) |
| **12/11（已生效）** | **Qoder Service Accounts** | [官方退役通知](https://docs.qoder.com/release-notes/model-retirement-notice)仅 Service Accounts 的旧模型及 Performance 模型档退役，客户端相应项目此前已退役；须手动切换，不是订阅档停售 |
| **首续 ≥ 12/12** | **OpenKodo 老订户** | [官方计费条款](https://openkodo.ai/docs/billing#changes-in-december-2026)：图片改钱包、指定模型下调月上限；视频已于 12/06 对所有账户改为仅钱包 |
| **12/12（北京，分批推出）** | **ChatGPT Work / Codex** | [GPT-6.3 Astra 发布](https://openai.com/index/introducing-gpt-6-3-astra/)覆盖符合资格的 Plus / Pro / Business / Enterprise / Edu，不等于各账户同时可选；Business 须在同一工作区分别查看 Work 与 Codex 模型选择器，ChatGPT 登录的 Codex CLI 至少 `0.177.1` |
| **12/08 01:00 至 12/13 00:00（北京·已到期）** | **Qoder 国际版 MiniMax M4** | [活动规则](https://docs.qoder.com/events/minimax-m4-discount)：每日免费池（0×）已于 `12/13 00:00` 按期结束，`0.16×` 是活动期内用尽当日免费池后的倍率；期后是否延续待核 |
| **12/13 08:00（北京·已到期）** | **CommandCode Provider API · SubQ** | [官方文档](https://commandcode.ai/docs/provider)：Savant 1.4 上期活动截止，最多 `2,000 次/日`；不是 OpenKodo 同模型活动 |
| **12/14（计划退役）** | **GitHub Copilot** | [官方公告](https://blog.github.com/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/)计划退役 Fable 5 / Haiku 4.5（个人年付保留）/ Gemini 3.8 Flash / Argon / Grok 4.6 / Kimi K3（截至 `12/14` `Kimi K3` 仍标 `To be announced` 无替补）；[支持列表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)仍列部分型号，未核实全部账户切换完成 |
| **12/14 起（分批）** | **ChatGPT / Codex** | [发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)与[共享额度规则](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)：已切换的工作区内，高推理聊天与 Codex 共用额度，Instant 文字聊天不扣。Plus / Business Standard 须同时有 `5h` 和周余量，Pro / Business Premium 仅周窗口；`5h` 重置不补周额 |
| **12/14 22:41（北京）** | **OpenKodo · Max / Ultra** | [官方拟停售两档](https://x.com/OpenKodo/status/2132486061305831505)，称现有订户不受影响；[后续公告](https://openkodo.ai/announcements/plan-upgrade-2026-12)确认停止公开新购，有效订户保留权限，正常续订含到期后 7 天宽限 |
| **12/15 09:00（北京）** | **OpenKodo · Flash 1214** | 从[仅钱包](https://x.com/OpenKodo/status/2132540763829657913)改为[全套餐可用](https://x.com/OpenKodo/status/2132642004568051967)。当时仅列 Lite / Go / Pro `$40 / $100 / $250`，仅作旧快照，不推算 Max / Ultra 单模型上限 |
| **12/15 公告（早期快照）** | **OpenKodo · 新旧订户** | [Lite / Go / Pro](https://openkodo.ai/announcements/plan-upgrade-2026-12) 月上限 `$60 / $120 / $250`，当时记 7 天 `$15 / $30 / $60`（已更新，见下）。存量默认下次月度重置切换；主动切换则新窗口与调整的模型上限同时生效，不叠加旧额度 |
| **12/15（时刻 / 时区未公布）** | **CommandCode Provider API · Ember** | [官方文档](https://commandcode.ai/docs/provider)：Muse Ember 1.1 上期免费路由不扣点数、无每日请求上限；未核实续期，不继续按免费预算 |
| **12/15（时刻 / 时区未公布）** | **OpenKodo · GPT-6.3 Astra** | [套餐页](https://openkodo.ai/pricing)及[活动公告](https://x.com/OpenKodo/status/2131745336968561129)：输入 / 输出每百万 `$4 / $20`。[计费页](https://openkodo.ai/docs/billing)标明 Max / Ultra 可锁当期半价。原公告中已付费 Max 自动享至当期结束、每月最多原价 `$250` 的规则不外推至 Ultra。[新规 Go 未列旗舰，Pro 单用 `$45`](../openkodo-models.md) |
| **12/16 10:12（北京·复核）** | **OpenKodo · Ember** | [公开接口](https://api.openkodo.dev/api/public/plans)已标 `wallet_only: true`；[调整公告](https://openkodo.ai/announcements/plan-upgrade-2026-12)说明限免结束后走钱包。旧免费实测不代表当前扣款，实际切换时刻待核 |
| **12/16 晚间复核** | **OpenKodo · 窗口更新** | [现行新规](https://openkodo.ai/docs/billing)以月池 `15% / 30%` 为 5h / 7 天上限。Go 月等效 `$120`，短窗 `$18 / $36`，`1017` 和 `1214` 混用不叠加 |
| **12/16 晚间复核** | **OpenDesign · Flash 1214** | [Go / Plus 月等效](https://open-design.ai/zh/pricing/) `$140 / $190`，活动周谷价等效 `$71.43 / $95.24`。不加赠、不改变重置时间；起止待核，非 10 月 Motion Week |
| **至 12/16 12:00（北京）** | **腾讯云个人 Token Plan** | [活动一](https://cloud.tencent.com/document/product/1823/140042)更正原 `12/15` 截止记录，含通用版托管 `1017` 3 折。以请求发起时间判断；托管 `1214` 见 `12/31`，原厂直供不适用 |
| **2026-12-16 → 2027-01-15** | **ClinePass · 停售与迁移** | [官方时间表](https://docs.cline.bot/joining-replit#timeline)：停止新购、续费和自动充值；存量订阅和积分到期后，原有任务需改用其他模型提供商。开源客户端不会一并停用 |
| **至 12/17 16:00（北京）** | **CommandCode · SubQ** | [Savant 1.4 限免](https://commandcode.ai/docs/resources/pricing-limits)：每账户 `1,000 次/日`，北京 `08:00` 重置，启动会话须有 `$1` 余额。支持 `CMD_ZDR=1`，不沿用上期 `2,000 次/日` |
| **12/17 13:00（北京）** | **OpenKodo · 支付** | [Amex 付款已暂停](https://x.com/OpenKodo/status/2133426976715325825)，未公布恢复时间。使用该卡续费前先核对付款方式 |
| **12/17 14:28（北京·预告）** | **OpenKodo · 中国新用户** | [将暂停接收来自中国的新用户](https://x.com/OpenKodo/status/2133449284045713689)，生效时间未公布。官方称现有用户不受影响，订阅中断后重开资格未说明 |
| **12/18 20:00（北京）** | **Kimi Code Plan** | [官方模型公告](https://www.kimi.com/code/docs/kimi-code/models.html)：`k3` / `k3-256k` 下线，可切至 `k3.1-pro` 或其他可用模型；不外推到 Moonshot 公共 API |
| **至 12/21 23:59:59（已到期）** | **火山方舟 Agent Plan 个人版** | [MiniMax M4 活动](https://docs.volcengine.com/docs/ark/agent-plan-personal-model-discount?lang=zh)：12/08–12/21 抵扣系数 `2 → 1.6`，**未延期已恢复 `2.0`**；`GLM-5.4` 8 折已延期至 `2027-01-31` |
| **12/22 回调复核** | **OpenCode Go / Plus · Step 5** | [官网套餐表](https://opencode.ai/console/go) **`Step 5` 提额已回调**：Go `$60→$15/月`（`1,700→426 次/5h`）、Plus `$180→$60/月`（`5,110→1,700 次/5h`），目录显示 `32 models` |
| **至 2027-01-05 08:00（复活翻倍）** | **CommandCode · Crux Alpha** | [Provider DEAL](https://commandcode.ai/docs/provider)：`12/23` 重新上线并由 `500` 翻倍至 **`1,000 次/日`**（至 `00:00 UTC Jan 5`）；余 `glyph-cluster / flint-v1.1 / beam-contributor` 各 `1,000 次/日` |
| **至 12/22 12:59（已到期）** | **Perch AI · `1214` 限免 / `5.6` 上线** | [官方公告](https://www.perchai.app/announcements)：全档无限免费 `1214` 已过 `12/22 12:59`，**Pro/Ultra `2×` 限额至 `12/31`**；`12/21` 首日上线 **`Claude Opus 5.6 / Sonnet 5.6`**（`Opus 5.6` 留 30 天+人工审查） |
| **12/23 08:00 起（北京）** | **CommandCode · Provider API 强制 Session ID** | [官方 Provider 文档](https://commandcode.ai/docs/provider)：`GOAT / Pro / Max` 调用聊天接口须传 `CommandCode-Session-Id`（或兼容回退头），缺失返 **`HTTP 400 session_id_required`**（不扣费）；注：排障页标 `00:00 UTC`、主文档标 `23:59 UTC`，建议一律带头；同日实查上线 `Claude Opus/Sonnet 5.6`（`Opus 5.6` 限 `Max` 起） |
| **12/24 00:00（北京）** | **腾讯 QClaw 正式停服** | 按期停服，本地备份与一键迁移 `WorkBuddy`（领 `1,000` 积分）开放至 **`2027-03-24 00:00`** |
| **12/30 00:00（北京）** | **腾讯云 TokenHub / Token Plan · `hy3` 下线** | [公告 `2602`](https://cloud.tencent.com/announce/detail/2602)：下线 5 款旧混元模型，其中 **`hy3` 对 Token Plan 个人版自动切至 `hy4-flash`**（按新模型计费），其余 4 款不自动切换 |
| **12/18（已提前结束）** | **CodingPass 早鸟价** | [官方 changelog](https://codingpass.ai/changelog)：早鸟提前一周终止（老订户仍锁价）；当日快照（非现价）：新购 Go 首月 `$10`、次月起 `$20`（年 `$200`）；Plus 限时 `$30`（Regular 牌价 `$50`）、Pro 限时 `$100`（Regular `$130`）；同日 `DS V4.1 Flash` 全档升级 `1214` |
| **至 2027/01/08 12:00（北京）** | **腾讯云个人通用 / Hy Token Plan** | [活动一~三](https://cloud.tencent.com/document/product/1823/140042)（`12/31 16:58` 更新）：**`1214` / `1017` 3 折与多款折扣（`GLM-5.3/5.3-Flash` 4 折、`GLM-5.4` 6.5 折、`K3.1 Pro`/`Step 5` 5.5 折、`Hy4.1 flash` 8.8 折）延至 `01/08 12:00`**；**`Hy4` 5 折延至 `2027-03-31 23:59:59`**；`Kimi K2.7 Code` 确认 **`2027-01-07` 下线** |
| **限时（按量+赠金）** | **FPT Token Factory（日本节点）** | [DS V4.1 Flash 1214 页面](https://factory.fpt.ai/models/deepseek-v4.1-flash-1214)：Starter Plan 绑卡充 `$5` 赠 `$20` Credits；`1214` 限时 5 折（输入 `$0.14/M`·输出 `$0.60/M`·缓存 `$0.0015/M`），非固定月付订阅 |
| **12/31** | **GitHub Copilot / 腾讯云** | **Copilot Fusion 模型费用 30% off** 结束；**腾讯云 TokenHub 旗舰 Hy4 按量 5 折**（23:59:59 北京）结束 |
| **至 12/31** | **ChatGPT Business** | [官方额度说明](https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits)：支持模型的 Work / Codex Fast 暂按 Standard 速率扣随席额度或工作区点数，适用 Standard / Premium 席位；另有新工作区每周随席额度翻倍，仅限 11/23–12/07 创建的工作区，Standard 的 5h 限制仍在，已有或重新激活工作区续费不触发翻倍 |
| **至 2027/01/09** | **Google AI Ultra × OpenCode 等 7 个工具** | [Google 试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)：符合条件的个人 Ultra 付费订阅者通过 OAuth 共用一份独立月额度（未公布数量）；不含 Pro、家庭共享成员、Workspace，不是 OpenCode Go 权益或 API Key 余额。支持 Gemini 4 Neon / Hydrogen / Carbon 和 Gemini 3.5 Flash-Lite；按 Google 免费服务条款处理数据，不代表 ZDR。官方仅公布截止日期 |
| **至 2027/01/31 23:59:59** | **火山方舟 Coding Plan 个人版** | [GLM-5.4 活动延期](https://docs.volcengine.com/docs/ark/coding-plan-personal-model-discount?lang=zh)；GLM-5.4 / DeepSeek V4.1 Flash / Kimi K3.1 Pro 可用量分别相当于 Agent Plan `8 / 3 / 5` 折活动 |
| **至 2027/01/31** | **智谱 GLM Coding Plan** | [官方套餐概览](https://docs.bigmodel.cn/cn/coding-plan/overview) **`GLM-5.3-Flash` 5 折由 `12/24` 延期至 `2027-01-31`**（系数 `1.15 / 0.28 / 4`，非高峰叠乘 `0.5×`） |
| **常年 / 待核** | **Z.ai GLM Coding Plan** | 季付 8 折 / 年付 7 折（11/30 官方确认）；GLM-5.4 已全量开放（1.5× GLM-5.3 额度） |
| **常年** | **OpenKodo** | 年付「付 10 得 12」省 16.7%（Go $99 / Pro $199）；Pro 池 11/28 起已升至 $250 |
| **已下线（12/07 确认）** | **Atlas Cloud** | 原「Get up to 20% extra credits when you top up」充值加赠文案已于 `12/07 21:15` 从官网撤下 |

> **Business 额度要分别看**：同套餐、Standard 速度下，已有 Work / Codex 随席用量的 Business 席位，GPT-6.3 Astra 的**随席用量约为 6.2 Astra 的 3 倍**。用到购买的工作区点数后，两模型在 Standard 速度下**每 token 扣点相同**；不是总额度翻倍、固定请求数或直接 API 降价。[官方说明](https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits)。[Tibo](https://x.com/thsottiaux/status/2131981965352116608)称该 `3×` 为长期调整，与 `12/31` 到期的 Fast 同价活动不同。

<details>
<summary><b>🕒 展开查看：已结束或历史窗口对照</b></summary>

| 日期（2026） | 事件 |
| :--- | :--- |
| **12/10 00:00（北京）** | 腾讯云 TokenHub / CloudBase 下线 4 个旧版 DeepSeek V4 Flash 原厂直供 ID（迁往 `deepseek/deepseek-flash`） |
| **10/20 起当周** | [OpenDesign Motion Week](https://x.com/OpenDesignHQ/status/2112515534810173854)：DS V4.1 Flash 1017 历史全日谷价活动，不另赠额度；残留定价页文案不代表仍有效，[FAQ](https://open-design.ai/help/faq/)明确常态全天固定费率。 |
| **11/09** | 阿里云百炼 Token Plan 个人版调价 / 加量生效 |
| **11/21 18:00** | OpenDesign 黑五加码开始 |
| **11/27** | Black Friday；OpenKodo 复核无活动 |
| **11/28** | OpenDesign `/pricing` 撤 BF 文案（HTML 常量仍保留 12/05）；Atlas BF 加赠仍无日期 |
| **11/29** | OpenKodo Pro 池涨至 $250；CommandCode v1.93.5；DeepAI 上线黑五 30% off；Copilot Fusion 延长至 12/31 |
| **11/30** | Cyber Monday：OpenCode Go Gemini 4 Argon 50% off（官方 pricing 页未见，标待核） |

</details>

---

## 2. 按预算 / 场景横向选型

<a id="five-dollar-picks"></a>

### 2.1 💵 真 `≤$5` 超性价比订阅专区（官网直链 · Token TTL · 溢出 · ZDR 辣评）

> [!TIP]
> **准入红线（不收首月诱饵）**：本区**只收录常驻价 `≤$5/月` 或一次性 `$5` 算力券**的方案；凡“首月 `$3/$4.9/$5`、次月翻倍涨至 `$6/$10/$20`”的促销诱饵（如 `Qoder Intl` 首月 `$4.9`、`EastRouter` 首月 `$5`、`百炼国际` 新客 `$3/$5`）**一律拒之门外**，避免按首月低价误导长期预算。

| 方案（评分 / 形态） | 价格 & 官网直链 | Token TTL（有效期 / 重置窗 / 结转） | TTFT 首字 / 平均延迟 / TPS | 溢出扣费（Overage / 熔断） | ZDR 与隐私红线 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Vercel Token Pass**](https://vercel.com/docs/ai-gateway/token-pass)<br/>**`85 / 4.3★` · A 级**<br/>*(常驻月付)* | **`$5/队·月`**<br/>[官方文档](https://vercel.com/docs/ai-gateway/token-pass) · [密钥说明](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing#token-pass-api-keys) | **订阅月清零（不结转）**；基础档固定 **`5h` 窗 `20%`**（`GLM 5.3 $100` / `GLM 5.4 $75` / `DS Flash $50` 共享单月池） | `🔍 无公开 TTFT / 均值`<br/><sub>单上游 `Wafer`，暂无公开订阅池基准</sub> | ⚠️ **标准 Key 耗尽或上游故障会静默回退 PAYG！** 必用 **Token Pass 专属 Scoped Key**（短窗 `429` / 月池 `403` 硬熔断） | ✅ 实际承接（单上游 `Wafer`）**默认 ZDR**；⚠️ **一旦用标准 Key 回退备用供应商，不保证默认 ZDR！** |
| [**PGSGrove Taster**](https://api.pgsgrove.com/plan/)<br/>**`81 / 4.1★` · A- 级**<br/>*(常驻月付)* | **`$3.99/月`**<br/>[套餐页](https://api.pgsgrove.com/plan/) · [倍率表](https://api.pgsgrove.com/docs/usage-rates) | **月清零（`670M` Flash）**；`5h` **`1/8`** / 周 **`1/2`**；❌ **`Taster` 不享 `10` 天结转银行**（`Basic $12.95` 起才有） | `🔍 无公开 TTFT / 均值`<br/><sub>有 [状态页](https://status.pgsgrove.com/)，无量化延迟/TPS</sub> | 无自动保底：超额或撞 `5h`/周窗即限流（`Basic+` 才有每日 Flash 保底）；Flash 额度含半价促销（无截止日，恢复后约减半） | 🟡 美国马萨诸塞 LLC，**不卖数据/不训练/无广告追踪**；**非全站 ZDR**（PGS AI 存记忆，特定情形允许人工审查） |
| [**Relace Scrips**](https://relace.ai/scrips)<br/>**`80 / 4.0★` · A- 级**<br/>*(一次性券 · 限 1 张)* | **`$5` / 张**（`$125` 算力）<br/>[Scrips 页](https://relace.ai/scrips) · [ZDR 政策](https://relace.ai/legal/zero-data-retention-policy) | **自购入起 `30` 天硬作废（不结转）**；**无 `5h` / 周窗切帽**（`5M TPM`），**每组织限买 `1` 张、先到先得** | `🔍 无公开 TTFT / 均值`<br/><sub>有 [状态页](https://status.relace.ai/)，无公开定量延迟/TPS</sub> | 用完即止（**无续费涨价套路**），超出仅在自充 PAYG 时按 `$0.10/$0.002/$0.40` 计费；滥用封号全额退款 | ✅ **本区最强 ZDR**：独立成文 Policy（**优先级高于隐私政策**），覆盖 Prompt/源码/Output，KV 仅易失内存、绝不落盘/训练/员工查看 |
| [**RouterPlus DS Pass**](https://routerplus.com/deepseek-pass/)<br/>**`79 / 4.0★` · B+ 级**<br/>*(常驻月付 · 暂停新购)* | **`$5/月`**（`$125` 峰值）<br/>[Pass 页](https://routerplus.com/deepseek-pass/) · [条款](https://app.routerplus.com/pass/terms) | **订阅月清零（不结转）**；**无 `5h` / 周窗**（**首购/升级 `24h` 限 `20%`**，续费不限）；`5` 并发 / `60 RPM` / `6M TPM` | `🔍 无公开 TTFT / 均值`<br/><sub>新上线无公开定量基准或 SLA</sub> | ⚠️ **默认开启 PAYG 溢出扣预付余额！**（`$0.04/$0.0008/$0.16`，不自动扣卡，但有余额且忘关开关会静默烧光） | ✅ `EVO HQ Inc`（特拉华·YC），默认 **ZDR** 端点不存正文；无公开 SOC 2 报告链接 |
| [**CommandCode GO**](https://commandcode.ai/zh/pricing)<br/>**`71 / 3.6★` · B- 级**<br/>*(常驻月付 · 警示)* | **`$1/月`**<br/>[定价页](https://commandcode.ai/zh/pricing) · [Terms](https://commandcode.ai/terms) | **月清零（不结转）**；限免模型日限 `1,000 次/日`（如 `Crux Alpha` `01/05` 止）；Terms 明写**赠额随时可撤** | 自报 **`P50 965ms`** *(06/25 旧)*<br/><sub>社区：下午高峰 **`10–40s`**；`$1` 档不含外部 API</sub> | **`$1` 档不含外部 API**；升级档曾暴露缓存失效暴扣与 `/internal/usage` 不同步，且 Terms 仅保 `1:1` 额度 | ❌ **限免模型（`Glyph/Flint/Beam` 等）均无 ZDR**，明确可能留存并用于训练；严禁传敏感源码 |
| [**DeepRelay.ai**](https://deeprelay.ai/pricing)<br/>**`62 / 3.1★` · C 级**<br/>*(常驻月付 · 缓存坑)* | **`Base $0.99 / Plus $4.99`**<br/>[定价页](https://deeprelay.ai/pricing) · [隐私](https://deeprelay.ai/privacy) | 月池 `500M+50M` / `2.5B+250M`（周切 `25%`）；**不结转**；⚠️ **缓存输入 `1:1` 全额扣额**（编码长上下文秒空） | `🔍 无公开 TTFT / 均值`<br/><sub>暂无可验证第三方定量实测</sub> | 超额截断（无高倍溢价保证）；`GLM 5.4` `12×` / `Kimi K3.1 Pro` `30×` 暗倍率极易意外烧穿 | 🟡 特拉华空壳 `Deeprelay, Inc.`（无自然人创始人）；宣称内存 ZDR，但 **Batch 留 `30d` / 风控日志留 `90d`** |
| [**OpenKodo Lite**](https://openkodo.ai/pricing)<br/>**`54 / 2.7★` · ⚠️ 避坑**<br/>*(常驻月付 · 公开实体)* | **`$4.9/月`**（`$40`）<br/>[定价页](https://openkodo.ai/pricing) · [隐私](https://openkodo.ai/legal/privacy) · [状态页](https://openkodo.ai/status) | 订阅月重置，已收紧至 **`5h 10%` / `周 25%`**；首页写 `3` 并发（旧 FAQ 写 `5`） | 标准 **`5.8s`** / **`227 tok/s`**<br/><sub>`01/02 18:54` 实时中位数（无 P95/均值）；**Max `10.6s`** / 钱包 `0.7s` / Free `1.2s`</sub> | 历史多次出现 `402` 额度/溢出异常；部分地区暂停新购且已停 Amex 付款 | 🟡 **`GRAEVO TECHNOLOGY PTE. LTD.`**（新加坡 `UEN: 202611211W`）；平台 `0-day` ZDR，**但上游按各自商业 API 政策处理（非全链路 ZDR）**；`12/22–23` 故障 `11h+`、`01/01` 降级 `6m` |

> *延迟口径说明：除 `OpenKodo`（官网实时 API 中位数，无 P95/均值）与 `CommandCode`（半年前自报 P50 + 社区高峰体感）外，其余 5 家目前均无公开可验证的订阅池 TTFT / 平均延迟基准，统一标注 `🔍 无公开 TTFT / 均值`（完整榜单见 [ttft-latency.md](./ttft-latency.md)）。*

#### 🔥 逐家辣评（专治「看着便宜、用着肉疼」：溢出 / ZDR / 暗扣深扒）

1. **Vercel Token Pass（`$5` 档守门员）**：大厂背书 + 默认 ZDR + `GLM 5.4 $75` / `GLM 5.3 $100` / `DS Flash $50` 真实可验，是 `$5` 档唯一配得上 **A 级**的常驻方案。**最大的雷只有两个**：① **如果你懒得建 Scoped Key，用标准 Key 一旦撞 `5h 20%` 窗或上游抽风，Vercel 会静默把你切到 PAYG 按量计费，并且备用供应商不保证 ZDR**——代码隐私和钱包双穿帮；② 只有 `9` 个模型 ID 且当前押注单上游 `Wafer`，属于“买的是极致稳妥的单点工具”，不是万能百宝箱。
2. **Relace Scrips（`$5` 最猛一次性羊毛，抢到就是赚）**：按 DeepSeek 峰价给 **`25×`（`$125`）**，哪怕拿 Relace 自家已经砍到骨折的 PAYG 单价算，依然有 **`8.33×`**！更难得的是它**把独立 `ZDR Policy` 写得比很多上市大厂还干净**（明文规定优先级高于隐私政策、KV cache 只放易失内存）。**唯一槽点**：它是**一次性 30 天作废券、每组织限 `1` 张、先到先得**，不能当长期主力月卡依赖；但只要能买到，把它当 `DS 1214` 的一个月高强度弹药包毫无悬念。
3. **RouterPlus DS Pass（纸面神券，现实“空气抢购”）**：无 `5h/周窗`、`25×–30×` 峰值、真缓存价 `$0.006/M`、YC 背景 + 默认 ZDR，参数党看了直呼真香。**但现实很骨感**：`01/01 23:00` 放号 `5,000` 席后，`$10/$50` 光速歇菜，`$5` 凌晨闪开几小时到上午又全线退回候补——**抢不到一切归零**。另外千万记得检查后台：**溢出默认开着 PAYG**，账户里如果充了预付余额又不关开关，跑飞了会直接把余额啃光。
4. **PGSGrove Taster（`$3.99` 全场最低门槛多模型，但别当完整版用）**：`$3.99` 就能不锁档碰 `31` 款开源（含 `DS 1214`、`GLM-5.4`、`MiMo V2.6 Pro`），不卖数据不训练。**但刀法精准**：最值钱的 **`10` 天结转银行**和**每日 Flash 保底**都被锁在 `$12.95` Basic 以上，`Taster` 就是纯纯 `670M` 尝鲜包；而且 `670M` 是建立在“半价促销（无截止日）”上，哪天取消直接腰斩。隐私上也不是全站 ZDR，涉密仓库慎用。
5. **CommandCode GO（`$1` 钓鱼线，不是编码神器）**：`$1` 听着像白送，但**根本不含外部 API**，真正想挂 Claude Code / OpenCode 还得往上加钱。那些 `1,000 次/日` 限免模型（`Glyph / Flint / Beam` 等）全都不支持 ZDR，明写可能留存训练。加上 Terms 白纸黑字只保 `1:1`、赠额随时可撤不结转，属于典型的“**用最便宜的价钱，把你引流进条款最单边的生态**”。
6. **DeepRelay.ai（缓存全扣 = 隐形刺客）**：`$0.99 / $4.99` 标着 `500M / 2.5B` 吓死人，但**编码 Agent 一轮对话 80%–95% 都是缓存命中输入，它按 `1:1` 全额扣你的额度**！再叠上 `GLM 5.4` `12×`、`Kimi K3.1 Pro` `30×` 的倍率，实际体感比账面缩水一个数量级。主体又是无自然人创始人的特拉华空壳，风控日志留 `90` 天——**图便宜买它，最后多半气得切回正经网关**。
7. **OpenKodo Lite（`$4.9` 避坑：实体补齐了，稳定性还没补齐）**：`12/31` 条款更新终于公开了新加坡法人 **`GRAEVO TECHNOLOGY PTE. LTD.`**（`UEN: 202611211W`）并写清平台级 `0-day` ZDR（合规从 `3` 提至 `7`），这点值得肯定。**但依然是避坑档（`54 / 2.7★`）**：① **稳定性硬伤（`2/13`）未改善**（`12/22–23` 挂 `11h+`，`01/01` 又降级 `6m`）；② 窗口从 `15%/30%` 收紧至 **`5h 10% / 7d 25%`**，`Lite` 5h 仅 `$4`；③ **平台 ZDR ≠ 全链路 ZDR**（上游按各家政策处理），且暂停 Amex 与部分地区新购。

> **一句话决策**：**要稳妥常驻选 `Vercel Token Pass`（务必建 Scoped Key 防溢出破 ZDR）**；**要极致爆量先抢 `Relace Scrips`（30 天烧完即止）**；**多开源尝鲜看 `PGSGrove Taster`**；**`DeepRelay` / `OpenKodo` / `CommandCode $1` 的限免 ZDR 雷区请直接绕道。**

---

### 2.2 全预算段场景选型总表

> 表内分数为旧版权重下的历史快照，最新评分以[首页](../README.md)为准。

| 你的场景 | 推荐方案 | 备注 |
| :--- | :--- | :--- |
| **日常编码、开源模型为主、追求高杠杆** | **OpenCode Go**（$10/月，[套餐表 31 款](./models-matrix.md#1-opencode-go31-款实采目录全量额度矩阵)；**89/4.5★**）或 **OpenDesign Go**（$10→1214 限时月等效 $140，**82/4.1★**） | OpenCode 矩阵全公开，需留意 Console 历史泄密（纯 CLI 建议本地存 key）及会话标识兼容性；OpenDesign 的谷价周等效不能与月额叠加 |
| **🚫 OpenKodo（不推荐购买）** | **OpenKodo Lite / Go / Pro**（Max / Ultra 仅存量） | Go 新规月额 `$120`，5h / 7 天 `$18 / $36`，GPT 旗舰从 Pro 起；[历史 `402`、倍率实测与当前接口](../openkodo-models.md)分开看。替代可比较 **OpenCode Go / OpenDesign / CodingPass** |
| **重度依赖 Claude 旗舰** | **CodingPass Plus**（限时 $30，Opus 5.6 $200/月，**72/3.6★**） | 只要 Claude 可看纯 Claude plans（$25 起）；运营主体为 NewRate LLC；注意无公开 SOC 2 报告/OAI 像素/[付款后 14 天内且首月共享额度用量 ≤5% 才可申请常规全退](https://codingpass.ai/refund-policy)与无个人 PAYG 充值 |
| **需要旗舰 + 兼容 API 端点** | **OpenDesign Pro/Max** 或 **CommandCode**（按模型选档） | [CommandCode GPT-6.3 Astra](https://commandcode.ai/models/gpt-6-3-astra) 从 Max `$100` 起，不含在 Pro `$20`；Terms 只保 `1:1`、赠额可撤且未用不结转 |
| **多人团队共享** | **OpenDesign**（工作空间不限人数）· **OpenCode Go Teams**（$20/人·月，1 席起，额度独立）· **CommandCode Teams**（$40）· **CodingPass Team**（$200/5 席） | OpenDesign 按工作空间不收席位费 |
| **想精确核算每 token 成本** | **Atlas Cloud**（Lite $20，倍率表全公开） | 支持 20+ 编程客户端，仅含 17 款开源模型（周一 `00:00 UTC` 重置，算式未单列 cache 价） |
| **国内工具 / GLM-5.4** | **Z.ai GLM Coding Plan**（年付 7 折）· **CodeBuddy** · **Trae** · **通义灵码** | Z.ai 谷时（非工作日 14:00–18:00 UTC+8）半价积分 |
| **严格隐私 ZDR / 本地无限混合** | **Ollama Cloud Pro**（`$20→$60`，`82/4.1★`）· **Synthetic Go**（`$9/月`，`80/4.0★`） | **Ollama 严格 ZDR（不记录不训练）** + 本地无限；Synthetic 实为最长 14 天日志留存 + `3.4h +2%` 慢速再生；Chutes 已停订阅制 |
| **开源大流量 / 无速限加赠** | **Kilo Pass**（`$19/月`起，`82/4.1★`）· **NanoGPT Pro**（`$12/月`，`76/3.8★`） | Kilo Pass 无速限（5% 手续费+赠额月过期）；NanoGPT 缓存全额计入 60M 周池且 `17` 款模型按 `2×` 计费 |
| **零预算 / 白嫖** | **文心快码 Comate**（永久免费）· **OpenCode 限时免费**（有日限）· **AWS Kiro**（50/月） | ⚠️ **FreeBuff（`54/2.7★` 避坑）与 DeepAI（`50/2.5★` 避坑）含广告/AI训练授权条款，严禁传商业或敏感代码** |

---

## 3. 易误读话术避坑表

> [!WARNING]
> **订阅制 6 条核心防坑原则**
> 1. **限时杠杆会到期**：OpenCode Step 5 Preview 4 倍用量一个月内回落（$60→$15）；Space Bunny 转付费后 13 天下架。**按活动价做长期预算不可靠**。
> 2. **同价缩水真实发生过**：Charm Hyper 10.16 一夜缩水 7 倍；智谱 08.11 涨价 2.3 倍；Kimi 10.13 入门档砍掉 Kimi Code。**年付前先查第 5 节历史变动记录**。
> 3. **账单与缓存核对**：CommandCode 控制台 `/internal/usage` 有不同步报告且 Issue `#392` 暴露缓存失效暴扣、Terms 与宣传杠杆/结转存在冲突；OpenCode Go [会话标识](https://opencode.ai/docs/console/go/)缺失可能影响路由和缓存，亦有 Console `1.4%` Key 泄露史（2026-10）与误封自动续费反馈。
> 4. **看清续费价**：[OpenDesign](https://go.open-design.ai/#faq) 月付优惠后按原月价续；Ultra 最高档 `$600` 是首月价，`$400/月` 是首年预付 `$4,800` 的月均价。指定模型 `365` 天不限量只对应最高年付档。
> 5. **国内厂商黑五基本无活动**：真正的低价窗口是年付/连续包月折扣，或双 11/双 12。
> 6. **同名项目区分**：OpenKodo（`openkodo.dev`）与 `paxtone-studio/openkodo`（古道 CLI）是两个完全不同的项目。

| 厂商 / 宣传话术 | 实际是什么 |
| :--- | :--- |
| **Kimi `campaign/black-friday/rules`** | 长期首月砍价，次月原价 $19/月；仅中国大陆以外地区 |
| **Z.ai「首购 5 折」** | 可追溯到 GLM-4.6 时期（2025 旧活动）；当前官方常年折扣为季付 8 折 / 年付 7 折 |
| **CostBench 的「Black Friday Deals」页** | SEO 模板套用到所有厂商，实为自动生成 |
| **Atlas Cloud「BF 20% extra credits」** | 仅限充值加赠（top up），不是套餐折扣；倒计时空占位无日期 |
| **GitHub Copilot / Cursor / Windsurf 网传优惠码** | 实测券站无可用官方黑五订阅码；Copilot 仅 Fusion 模型费 30% off 至 12/31 |
| **TRAE International（`trae.ai`）** | Pro 已从 `$10` 涨至 **`$20/月`**（沦为 `1:1` 额度无高倍杠杆）；`2026-05-20` 国际隐私政策明文含 `train and improve technology`（无企业 ZDR） |
| **Flowith（`flowith.io`）** | 中英文定价页折扣口径冲突（Pro 英文 `-70%` vs 中文 `6 折`）且“等值 `$470–$15,005`”按视频非会员标价注水，**切勿盲目年付** |
| **Work / Codex 付费重置** | [仅限符合条件的个人 Plus / Pro](https://help.openai.com/en/articles/20001507-paid-weekly-work-and-codex-rate-limit-resets)，不适用于 Business。购买后立即重置 `5h` 和周额度，余量不叠加；新一周从重置后首次 Work / Codex 请求起算 |
| **Copilot CLI 会话限额** | [预览规则](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/set-session-limit)：最低 `30` AI credits；达到 `90%` 但未到 `100%` 时，若不调高或取消限额，下一次为不调用工具的收尾回复。在途响应可超额，并非硬封顶 |
| **华为云 MaaS Token Plan 个人版** | 通用 Token **不区分输入、输出与缓存命中**——在 90% 缓存命中的重度 Agent 下相当于 **`1:1` 全额扣额**，且每日限量限购 |
| **Amazon Q 停售传闻** | **非整体停售，而是分功能生命周期**：IDE 插件 `2026-05-15` 停新注册、`2027-04-30` 停支持；GitHub App `2026-11-18` 停新安装、`2027-01-30` 停支持（编程助手首选已调为 **Cline / Kiro**） |

---

## 4. 订阅制待核清单

| # | 待核项 | 现状 |
| :---: | :--- | :--- |
| ~~1~~ | ~~OpenDesign Go 至 Max 年付续费~~ | **✅ 12/13 已核实**：首年优惠后按原价续费（Go `$84→$120/yr`、Plus `$168→$240/yr`、Pro `$720→$1,200/yr`、Max `$1,200→$2,400/yr`），[Ultra 三档](https://go.open-design.ai/#faq)首年月均 `$200/$300/$400`，次年金额待核；另 Nano Banana 3 独立活动仍 `🔍 待核` |
| ~~2~~ | ~~OpenDesign Coding 款数~~ | **✅ 12/16 已核实**：Coding Plan 扩至 **`15 款`**（[Hunyuan 4 Flash 与 Hy4 Preview 分列](https://go.open-design.ai/)），全站 `57 款`；当前为 Year-End Sale |
| ~~3~~ | ~~Charm Hyper 四档价格与 Free 档~~ | **✅ 12/13 已核实**：Shred 五档（`$10/180wk`~`$200/1,200wk`）已由官方 Docs 确认；**Free 档已下线**；Shred 档非 ZDR 且 `10/14` 起用于训练 |
| ~~4~~ | ~~Atlas Cloud BF 20% 加赠日期~~ | **✅ 已下线**：`12/07 21:15` 官网复核原 `20% extra credits` 充值加赠文案已撤下 |
| ~~5~~ | ~~Amazon Q 停售传闻~~ | **已解除**：非整体停售，而是分功能生命周期（IDE 插件 `2026-05-15` 停新注册、`2027-04-30` 停支持；GitHub App `2026-11-18` 停新安装、`2027-01-30` 停支持） |
| ~~6~~ | ~~Grok Build（原 Cursor）一手细则~~ | **✅ 12/13 已核实**：[新订阅](https://docs.grok.com/x-subscription/pricing) Free / Plus `$8` / Premium `$30` / Super `$100` / Ultra `$200`；[Astra](https://docs.grok.com/build/agents-window/models/gpt-6-3-astra) 输入超过 `272K` 整单按输入及缓存 `2×`、输出 `1.5×` 计费 |
| 7 | **OpenCode Go Gemini 4 Argon 50% off** | 官方 pricing 页无促销 / 日期，`🔍 待核` |
| 8 | **CommandCode Provider API** | **✅ 12/16 已核实**：[Go 即使另有 Credits 也无 API 权限](https://commandcode.ai/docs/provider)（`403 upgrade_required`）。GOAT / Pro / Max / Team 依本档权限计费，无订阅可按量；支持 `x-cmd-zdr: 1`；MOAT 老用户续费待核 |
| ~~9~~ | ~~OpenKodo 峰谷时段定义~~ | **✅ 12/16 已核实**：[官方计费](https://openkodo.ai/docs/billing#usage-allowance)列 DeepSeek 峰时为周一至五北京 `09:00–12:00、14:00–18:00`；其余时段、周末及中国法定节假日按谷时半价，未实测账单 |
| ~~10~~ | ~~dl.new 免费额度~~ | **✅ 12/13 已核实**：直采 `dl.new/pricing` 与 `terms` 确认现行 Free 为免绑卡 **`10M tokens/周`**（每周一 `00:00 UTC` 重置，首次触顶赠 `50M`）；Launch 首月 5 折已于 `12/12 PT` 结束，新增 Ultra Fast 三档 |
| 11 | **海外隐私与地区拦截项（`🔍 待核`）** | `Qoder Intl`（完整 ZDR 及 M4 期后倍率）、`Poe`（完整企业 ZDR 细则）、[ClinePass 存量订阅](./coding-plans.md#clinepass-archive)（统一 ZDR 承诺与精确倍率表）、`T3 Chat`（未登录官网原表与 ZDR）、`Flowith`（运营主体与 ZDR）、`Abacus.AI`（个人版严格 ZDR 原文）、`FreeBuff`（四档小时数与条款原文）、`Synthetic`（隐私子页与 Terms 实体）、`Perch AI`（未披露运营主体；Ultra 含 `Claude Fable 5.2` 30 天保留+人工审查）；✅ `UplinkSwitch` 已实查确认（英文 `#pricing` → `Monthly plans` 直达 `/console/billing?buy=plus`） |
| 12 | **国内动态页与高档售价（`🔍 待核`）** | `火山方舟`（`Lite ¥49/Pro ¥200` 及 `2027/01/31` 模型折扣正文因文档拦截未直采）、`Kimi Code`（动态页人民币五档数字）、`腾讯 WorkBuddy`（国内 JS 空壳人民币定价）、`MiniMax M Plan`（国内 `Build/Scale` 人民币售价 & 各地区旧 ID 切换时间；[自部署 `1214` 已官宣](https://x.com/MiniMax_Code/status/2132718605339136248)）、`七牛云`（调用内容留存策略与推理精度）、`天翼云 TokenHub`（每百万 Token 积分折算倍率 & 是否纳 `1017/1214`）、`联通云星罗`（`5h/周` 限额、模型倍率与 DS 快照）、`讯飞星辰`（模型扣次倍率与 DS 快照）、`魔搭社区魔粒`（API-Inference 留存/商用边界 & 是否切 `1214`） |

---

## 5. 历史缩水与变更记录（年付前必查）

![OpenKodo 11/26–12/07 每日变动详单](../assets/openkodo-timeline-1126-1206.svg)

<details>
<summary><b>🕒 展开查看：订阅制平台历史变动记录（10.11 – 12.01）</b></summary>

| 日期 | 平台 | 变更 |
| :---: | :--- | :--- |
| 10.11 | OpenDesign | Design Plan 额度全线翻倍（价格不变） |
| 10.16 | **Charm Hyper** | 旧 $20 档 250 积分/**日** → Shred Classic 250 积分/**周**，**同价缩水约 7 倍**；Bundle 砍 60–80%；新增限流与并发限制；评分 3.5★→1★ |
| 10.20 | OpenDesign | Pro 档解锁 GPT-6 Astra / Opus 5.5 / Fable 5.1 / Gemini 3.8 Flash；团队版改工作空间制 |
| 10.20 | OpenCode | Space Bunny 从目录移除（转付费后仅存活 13 天）；MiniMax M3.1 Flash Free 转付费 |
| 10.20 | Charm Hyper | 模型目录 22→23 款 |
| 10.20 | CommandCode | 新增 Provider API $15、Teams $40 |
| 10.22 | OpenCode | Step 5 Preview「4 倍用量限时」结束，Go 档月额度 $60→$15 |
| 10.30 | OpenCode | 新增 Go Teams 档 |
| 11.09 | OpenDesign | Go 档月总额度 $120→**$220**（+83%）；新增 DS V4.1 Flash Eco |
| 11.09 | OpenCode | DS-V4.1-Flash 请求数 34,670→43,330 / 5h |
| 11.10 | OpenCode | LongCat 2.5 Free 回归限时免费 |
| 11.20–11.21 | OpenDesign | 旗舰池 18→**20 款**（新增 Muse Ember、Gemini 4 Neon/Hydrogen） |
| 11.21 | OpenDesign | 黑五 11/21 18:00 起生效 |
| 11.21 | OpenCode | DS-V4.1-Flash 43,330→43,300；Hy4 flash 标 New |
| 11.21 | Charm Hyper | 目录 23→**20 款**（7 款移除）；Prism 降价 in $3.27→$2.2 / out $16.33→$11 |
| 11.22 | OpenDesign | 黑五模板出现 23 条 / 区块标题 18 款 / 主区 20 款三处口径不一 |
| 11.23 | OpenCode | GLM-5.3 月额度 $500/$1,000 → **$200/$400** |
| 11.24 | OpenDesign | 跨语言冲突修复（英文 Plus 卡四款旗舰改标 Not included） |
| 11.24 | OpenCode | LongCat 2.5 转付费，免费 4→3 款 |
| 11.24 | CodingPass | 新开 **Claude plans 四档**（$25 起） |
| 11.25 | OpenDesign | 黑五模板 24 条；首次记录「年付首年折扣 + 次年原价」；Coding Plan 口径订正为 11 款 / 12 行 |
| 11.25 | OpenCode | 新增 HungerG Free，免费 3→**4 款** |
| 11.25 | FreeBuff | 促销行「Slow」→「Efficient」（51h） |
| 11.26 | OpenKodo | 并发 Go 4 / Pro 8 → **20/20**；目录 82→**79 款**（下架 Fable 5 / Opus 4.5 / Sonnet 4.5） |
| 11.27 | OpenKodo | 黑五当天复核：官网与接口均无活动 |
| 11.28 | OpenDesign | `/pricing` 撤下 BF 文案；旗舰 20→**18 款**；Coding Plan 11 款 12 行→**13 款 14 行**（新增 Claude Haiku 5.5、GPT-6 Luna） |
| 11.28 | CommandCode | v1.93.2 → **v1.93.4**；补录 MOAT 档 |
| 11.28 | Charm Hyper | 目录 20→**19 款**（Inkling 移除） |
| 11.28 | FreeBuff | 「Unlimited」区改列 Solar Pro 4 / Solar Mini 4 |
| 11.28 | Atlas Cloud | BF 20% 充值加赠仍无日期 |
| 11.28 | OpenKodo | Pro 月度池 $200 → **$250**；聊天模型 40 → **32**、目录 79 → **71**（下架 Fable 5.1、Haiku 4.5、Opus 4.6/4.7/4.8、Opus 5、Sonnet 4.6、Sonnet 5） |
| 11.29 | CommandCode | v1.93.4 → **v1.93.5**（441 个版本） |
| 11.29 | CodingPass | Claude 线旗舰估算改为双档：Studio 51,300 Opus / 30,500 Fable；Ultra 103,000 / 61,000 |
| 11.29 | DeepAI | 上线黑五：`BLACKFRIDAY` 30% off（首月 Pro $6.99 / Mega $20.99 / Giga $69.99；首年 $62.99 / $188.99 / $629.99） |
| 11.29 | FreeBuff | 「Unlimited」确认 5 款并集（Beam 1.0 / Nemotron 3.5 Lightning / Glyph Cluster / Solar Pro 4 / Solar Mini 4） |
| 11.29 | GitHub Copilot | Fusion 模型费 30% off 由 11/30 **延长至 12/31** |
| 11.30 | OpenKodo | 目录 71→68（聊天 32→29）；下架 Fable 5.2 / Haiku 5.5 / Opus 5.5 / Sonnet 5.5；新增 `hy4-flash`；`hy4` 0.834/2.501→6/18、cache 0.042→0.3、Pro 150/6,000（×2.5） |
| 11.30 | DeepAI | `BLACKFRIDAY` 官方截止 `2026-12-03T23:59:00Z`（北京 12/04 07:59） |
| 11.30 | CommandCode | GO $1 含 API access with credits；Provider API $15 公开页消失、MOAT $10/月·$60/年待核 |
| 11.30 | OpenDesign | 官方 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00`；可见文案待核 |
| 11.30 | 智谱 / Z.ai | Coding Plan 季付 8 折 / 年付 7 折官方确认；GLM-5.4 向 Coding Plan 全量开放 |
| 12.01 | OpenKodo | 接口 `2026-11-30T16:34:16Z`：Pro 并发 **20 → 40**（`requests_per_5h` 140k、`RPM` 300）；`deepseek-v4.1-flash-1017` `offpeak_*` 归 `0` |
| 12.01 | Grok Build / Amazon Q | Cursor 更名为 **Grok Build**（12/07 起改 `@Build`）；Amazon Q 明确分功能生命周期停用 |
| 12.02 | **OpenKodo** | 接口 `2026-12-01T17:09:29Z`：**在售 68 → 37 款（-31）**——下架全系 Qwen/Kimi、`V4.1 Flash Eco`、`M3.1-Flash` 及全部图像(4)/嵌入(2)与 15 款视频；`glm-5.3-flashx` 涨至 `0.3944 / 1.3803` |
| 12.05 | **全网增量 & OpenKodo 复测** | OpenKodo 目录 `38 → 40` 款、`Flash Eco` 暗倍率由 `2.38×` 修复为 **`1.00×`**、`MiniMax-M4` 涨价至 `$1.05/$4.05`；OpenCode Go `31` 款（新增 `GLM-5.4`/`M4`，K3.1 Pro 上调 `$60/$120`）；CodingPass `27 → 24` 款（移 3 款 Gemini）；OpenDesign 旗舰扩至 `22` 款、黑五结束；DeepAI 黑五下线 |
| 12.06 | **OpenKodo & 全网核验** | OpenKodo 接口 `40 → 38` 款（移出昨日 `503` 的 `Haiku 5.5`/`GPT-6 Luna`，API `404` 而官网未撤）、`GPT-6.2` 实测 `2.67×–2.89×`、`6.1-terra` 注入 `~5,225` 系统 token、`MiniMax-M4` `503`；OpenDesign 转为 `Motion Week` + 7 折年付卡面；DeepAI 明确年付 75 折 |
| 12.07 | **OpenKodo 🚫 不推荐购买** | 启用 `allowances_enforced: true`（硬限额全面回滚）；Go 踢出 GPT 三款 + `FlashX`（`402`），Pro 主力模型上限暴砍 `67%–88%`；`Haiku 5.5` 回架即带 `4.69×`、`M4` `1.44×`；全部 `24` 款视频改为 `wallet_only`；新增 `Lite $4.99` 与 `Max` 首促 8 折 |
| 12.12–12.13 | **GPT-6.3 Astra 多端落地 & `12/13` 窗口到期** | **GitHub Copilot** 上线 `GPT-6.3 Astra`（按原厂标价 usage-based 计费）与 `Decision Models` 公测；**Grok Build** 上线 `GPT-6.3 Astra` 替代 `6.2 Astra`（扣第三方预付点数/`Other Models` 池）；**NanoGPT** 新增按量 `openai/gpt-6.3-astra`（`$8/$40`）；**OpenKodo** `12/13` 实时接口移除 `subq-savant-1.4` 并新增 `gpt-6.3-astra`；**Qoder Intl M4** 免费池于 `12/13 00:00` 按期到期；**腾讯 QClaw** 公告 `12/24 00:00` 停服 |
| 12.13 | **全网扩展并入、权重校准与晚间增量** | ① 海外 6 维校准为 `杠杆35+生态含新模型试用12`；② 全量审计修正 14 项并标记 `🔍 待核`；③ 晚间增量：**MiniMax M Plan** 官宣接入自部署 `DeepSeek Flash`；**Atlas Cloud** 横幅切为 `Alibaba HappyWan`（10% off，`$0.045/s` 起）；**`dl.new`** 核实 `10M/周` 免费池并上线 Ultra Fast 三档；**CommandCode** 移除已到期的 `subq-savant-1.4:free` |
| 12.14 | **年终大促、Copilot 退役生效与全网 12 家新品并入** | **全网发现并并入 12 家**（海外 `Antigravity/Poe/NVIDIA NIM/Puter.js/Bolt.new/v0`，国内 `天翼云/联通云/魔搭/摩尔线程/商汤/讯飞`）；**OpenDesign** 上线 `Year-End Sale up to 60% off`（`Pro/Max/Ultra` 无限量窗延至 `14d/30d/365d`）；**OpenCode Go** 确认 `31` 款（英文表复核 `30` 行）；**GitHub Copilot** 公告退役 6 款模型；**FreeBuff** 明确 `2026-12` 默认免费切为 `DS V4.1 Flash`（仍 ⚠️ 避坑）；**OpenKodo** `api/public/plans` 正式写入 `Ultra ($500)` 档并中立恢复 `42 / 2.1★` 评分 |
| 12.14 | **晚间 DS 4.1 Flash（`1017` vs `1214`）专题核查** | DeepSeek `12/14` 发布 `V4.1-Flash-1214` 并切换官方 API；实查全仓 27 项含 DS Flash 路由：海外仅 OpenDesign 为官方原厂直连（Eco 为低优先级队列非量化）、Ollama/Zro 为 `1017` 自建全精度、FreeBuff 明示可能 `Q8_0` 量化，其余多为 `1017` 未知聚合；国内百炼/腾讯托管/火山/华为MaaS/PPIO/千帆均为 `1017` 云托管，MiniMax 为 `DeepInfer` 自建全精度（版本未标），腾讯云原厂直供与魔搭 API 是否切 `1214` 标 `🔍 待核` |
| 12.15 | **12/15 巡检：`1214` 四平台上新与腾讯云个人折抵到期** | ① **OpenDesign**、**Ollama Cloud**、**OpenKodo**（`00:52Z` 写入接口，总目录 `46 → 47` 款）及 **阿里云百炼** 确认上线 `DeepSeek-V4.1-Flash-1214`；② **CodingPass**、**Atlas Cloud**、**CommandCode** 官网仍标 `1017`；OpenCode Go 后续中文实图确认 `1214`；③ **腾讯云 Token Plan** 个人积分折抵活动于 `12/15 12:00（北京）` 按期结束并恢复标准积分价 |
| 12.15 | **Flash 1214 分渠道复核** | OpenCode Go、OpenDesign 标准版、OpenKodo 套餐、Ollama `:1214-cloud` 及腾讯云原厂直供已明确；CodingPass 额度页仍标 `1017`，见[版本矩阵](./models-matrix.md#-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-15) |
| 12.15 | **补充收录 FreeMilk（⚠️ 避坑 `55 / 2.8★`）与 ClinePass（`72 / 3.6★`）** | ① **FreeMilk**：实采 `www.freemilk.ai/terms` 与 `/privacy-policy`，含 `DS V4.1 Flash 1214`，但默认商业授权训练/可构成 Sale/含 `trygravity.ai` 广告追踪；② **ClinePass**：`cline.bot/cline-pass` 官宣 `$9.99/月`（另收手续费），覆盖 GLM 5.3/Kimi K3/DS V4/M3/Qwen 并支持导出 OpenAI 兼容 Key |
| 12.16 | **套餐与活动更正** | [腾讯云](https://cloud.tencent.com/document/product/1823/140042)托管 `1017` 3 折改至 `12/16` 中午，`1214` 另至 `12/31` 中午；[OpenKodo](https://openkodo.ai/announcements/plan-upgrade-2026-12)上调 Lite / Go 月额但收紧周窗，Ember 改钱包；[ClinePass](https://docs.cline.bot/getting-started/clinepass) 5h 滚动、自然周 / 月，手续费为可能另收。更多见[当日复核](../changelog.md#2026-12-16-复核) |
| 12.17 | **ClinePass 停售归档** | [Cline 公告](https://cline.bot/)确认不再续费。[迁移说明](./coding-plans.md#clinepass-archive)列出账户、积分和客户端的处理方式。 |

</details>

---

## 6. 数据来源与验证

- **官方定价页**：`open-design.ai` · `opencode.ai/console/go` · `codingpass.ai`（含 `/claude`）· `commandcode.ai` · `atlascloud.ai/coding-plan` · `hyper.charm.land`（`/v1/models`）· `freebuff.com` · `deepai.com`（另核 `/chat/ai-code`）· `api.openkodo.dev/api/public/plans`（68 款快照）· `z.ai/subscribe` · `codebuddy.cn/docs/ide/Account/pricing` · `lingma.aliyun.com`
- **第三方监测**：[AIPlanHub](https://ai.hsnb.fun/aiplanhub)（[GitHub](https://github.com/HsMirage/AIPlanHub)，MIT）· [PlanLimits](https://planlimits.app/) · [AI//COST](https://aicost.tools/subscriptions/best/coding/) · [Danube Labs](https://danubelabs.net/en/blog/ai-coding-subscriptions-compared)
- **验证方法**：官方页抓取值与 AIPlanHub 巡检记录逐项比对；Charm Hyper / OpenKodo 因页面需 JS 渲染，分别以其 `/v1/models`、`api/public/plans` 接口为权威源。
