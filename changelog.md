# 📝 订阅制专题变更记录（Changelog）

> 本页仅记录**订阅制 Coding Plan 与编程工具**在每期复核时真实发生变化的数据，并标注复核时间。历史完整变动见 [deals-and-risks.md](./docs/deals-and-risks.md#5-历史缩水与变更记录年付前必查)。

---

<a id="2027-01-02-复核"></a>

## 2027-01-02 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **凌晨增量巡检 + 新增 `HIPS (68 / 3.4★)` + `RouterPlus $5` 开购 + `OpenKodo 22:09` 新故障 + `MiniMax` 大陆 `Build ¥469` 官方归档** | `2027-01-02 00:16` Gemini App + `ego-browser` / API 实查 [HIPS Pricing](https://hips.com/pricing) · [Coding](https://hips.com/coding) · [Privacy v1.28](https://hips.com/legal/privacy) · [RouterPlus](https://routerplus.com/deepseek-pass/) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [MiniMax 归档](https://platform.minimax.cn/docs/m-plan/monthly-offer) | ① **新增收录 `HIPS`（严格 `v1.1`：`14+16+9+11+10+8 = 68 / 3.4★`·C+ 级）**：已取消邀请制（`"Anyone can sign up."`），爱尔兰实体 **`HIPS Payment Group Limited`**（CRO `639131`，EU GDPR）；`PAYG $0` / `Pro $20`（含 `$25`、`1.25×`）/ `Business $200`（含 `$250`），**赠额按周发放当周过期不结转**；`33` 款 Chat（含 Opus/Sonnet 5.5、Gemini Carbon/Neon、DS 1214、GLM-5.4）+ `46` 图/音/Embedding + 三协议 + `hi` CLI 启动 15 Agent + 透明缓存单价；扣分：仅 `1.25×`、无 SLA、非全模型 ZDR、Funvibe 默认训练需关、人脸核验；② **`RouterPlus DeepSeek Pass`**：`ego-browser` 实测放号后 **`$5` 档已开放新购（`Get RouterPlus Pass`）**，**`$10/$50` 仍暂停/候补**；③ **`OpenKodo 00:15 CST`**：**`2027-01-01 22:09 CST`（`14:09Z`）新增一次局部路由降级**；实时指标标准 `5.5s / 283`、总网关 `5.0s / 277`、Max `2.3s / 225`、Free `4.4s / 259`、钱包 `0.6s / 242`；④ **`MiniMax M Plan`**：官方归档页确认大陆站原价 `Go ¥49 / Explore ¥119 / Build ¥469`（`Scale` 人民币仍待核）；⑤ **`OpenCode Go`**：API 仍 `40` 项无变动（DeepSeek ZDR 文档确认续签至 `2027-01-31`）；**无问芯穹 / OpenRouter** 仍无公开月付 Coding Plan | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`53+3` 家**），同步更新 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md`、`docs/deals-and-risks.md` |
| **早间增量巡检 + `RouterPlus` 再次全暂停 + `OpenKodo 11:00` 降级恢复 + 证伪百炼 `1810132` + `OpenDesign` 日本区活动** | `2027-01-02 11:00` Gemini App + `ego-browser` / API 实查 [RouterPlus](https://routerplus.com/deepseek-pass/) · [OpenDesign JP](https://open-design.ai/jp-campaign/) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [阿里云投稿](https://developer.aliyun.com/article/1810132) | ① **`RouterPlus DeepSeek Pass`**：`ego-browser` 实测凌晨 `$5` 短暂开购后，**`$5/$10/$50` 全三档已再次转为暂停新购/候补**（`We're adding capacity... Back soon`，无 ETA）；② **`OpenKodo 11:00 CST`**：`01/01 22:09–22:15 CST`（`6m`）局部降级**已恢复**；实时标准 `5.3s / 282`、总网关 `5.1s / 281`、Max `4.0s / 297`、**Free `1.0s / 249`**、钱包 `0.7s / 244`（今日 API 可用率 `99.39%`）；③ **证伪百炼 `1810132`**：实为开发者社区**个人用户投稿**（推广 ECS/轻量服务器），沿用到期前旧表，非官方延期公告；④ **`OpenDesign` 日本区 2027 新年活动**（`12/25–01/05 JST`）：日本访问限定免卡领 Go 4 天免费体验（已有 Go 送 Reset Card）+ X 分享抽 `1,000` 名 Go 1 个月 + 邀请榜瓜分 `$10,000`；⑤ **生态提示**：`Anthropic Claude Code` 假期双倍额度将于 **`2027-01-04 08:00 CST`**（`01/03 16:00 PT`）结束；**无新增未收录订阅**，`OpenCode Go` 仍 `40` 项无变动 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`（不调分、家数保持 `53+3` / `23`），同步 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/deals-and-risks.md` |
| **补充收录 `Relace Scrips`（`80 / 4.0★` · A- 级·一次性限 1 张）** | `2027-01-02 11:48` `ego-browser` 实查 [Scrips](https://relace.ai/scrips) · [Pricing](https://relace.ai/pricing) · [ZDR Policy](https://relace.ai/legal/zero-data-retention-policy) · [Privacy](https://relace.ai/legal/privacy-policy) · [Terms](https://relace.ai/legal/terms-of-use) | **严格 `v1.1` 6 维评分：`32+16+10+4+9+9 = 80 / 4.0★`（A- 级）**。美国法人 **`Squack, Inc.`**（品牌 `Relace`，OpenRouter 同款背书，有 `status.relace.ai`）；**`$5` 买 `$125` `DS V4.1 Flash 1214` 算力**（按官方峰值 `$0.30/$0.006/$1.20` 计 **`25×`**，折自家 PAYG `$0.10/$0.002/$0.40` 仍 **`8.33×`**）；**无 5h/周窗**（`5M TPM`）、真实缓存价 `$0.006/M`、**OpenAI + Anthropic 双协议**、**独立 ZDR Policy（优先级高于隐私政策，KV 仅驻留易失内存）**；扣分/限制：**一次性 `30` 天作废、每组织限 `1` 张、先到先得、仅单模型 `DS 1214`、无公开 SOC 2/并发请求上限/SLA** | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`54+3` 家**），同步更新 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md` |
| **新增「真 `≤$5` 超性价比专区」与动效彩色入口** | `2027-01-02 11:56` 基于 `data/scores.json` 与 `docs/ttft-latency.md` 既有实测证据整理 | 新增动效 SVG 横幅 [`assets/five-dollar-banner.svg`](./assets/five-dollar-banner.svg) 与 `README.md` 醒目橙标入口，并在 `docs/deals-and-risks.md#five-dollar-picks` 新增 `7` 款真 `≤$5` 方案横向表 + 逐家辣评（**严格剔除首月诱饵价**，详列官网直链、`Token TTL`、**TTFT 首字 / 平均延迟 / TPS**、溢出扣费与 ZDR 红线） | 复用既有文档不新建 `.md` 文件；通过 `sync_scores.py` 与 SVG XML 校验 |
| **重评 `OpenKodo`（`48 → 54 / 2.7★` · 仍属避坑，因公开新加坡实体）** | `2027-01-02 12:00` `ego-browser` 实查 [Terms](https://openkodo.ai/legal/terms) · [Privacy](https://openkodo.ai/legal/privacy) · [首页](https://openkodo.ai/) | **`12/31` 条款正式公开法人实体：`GRAEVO TECHNOLOGY PTE. LTD.`**（新加坡 **`UEN: 202611211W`**，声明不主动面向中国大陆）；隐私页写明平台级 **`0-day` ZDR**（不存正文/不训练，元数据 `24m`/账单 `7y`，上游各异见 `/docs/privacy`）；**严格 `v1.1` 重评：`21+10+2+8+6+7 = 54 / 2.7★`**（`合规 3→7`、`透明 8→10`；稳定性维持 `2/13`）；另实测首页已更新为 **`Lite $4.9 ($40)` / `Pro $19.9 ($200)`**（Go 转存量 `$120`）、窗口收紧至 **`5h 10% / 7d 25%`** | 改 `data/scores.json` 并由 `sync_scores.py` 自动重排海外主表（跃居 `DeepAI 50` 之上、与 `FreeBuff 54` 并列）与重绘看板 SVG；同步 `README.md`、`docs/deals-and-risks.md`、`docs/coding-plans.md` |

---

<a id="2027-01-01-复核"></a>

## 2027-01-01 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **元旦全网巡检 + `RouterPlus` 放号倒计时 + `Jev 1.16` 恢复 `2×` + `OpenKodo 17:52` + 腾讯云延期与下线确认** | `2027-01-01 17:54` Gemini App + `ego-browser` / API 实查 [RouterPlus](https://routerplus.com/deepseek-pass/) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [百炼个人版](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [腾讯 `130060`](https://cloud.tencent.com/document/product/1823/130060) / [`140042`](https://cloud.tencent.com/document/product/1823/140042) · [千帆文档](https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6) · [jia.je](https://jia.je/kb/en/software/coding_plan.html) · [ssdnodes](https://www.ssdnodes.com/learn/lang/zh-hans/minimax-m-plan-china-vs-global-pricing) | ① **`RouterPlus DeepSeek Pass`**：`ego-browser` 实测挂出 **`5,000 new RouterPlus Pass seats open in 05:05:44`**（约今晚 **`23:00 CST`** 放号，全三档 `$5/$10/$50`，Max 极少）；条款微调为 `buying or upgrading` 首 24h 限 `20%`；② **`OpenCode Go` API**：目录保持 **`40` 项**；**`jev-1.16` 5 折到期**（`multipliers` 自 `2027-01-01` 生效 `factor: 2`，输入 `$0.021→$0.042/M`）；③ **`OpenKodo 17:52 CST`**：**标准回落 `5.3s / 280`**、总网关 `5.0s / 276`、Max `3.5s / 247`、Free `3.8s / 269`、**钱包 `0.6s / 257`**（无新故障，今日 API 可用率 `99.55%`）；④ **`腾讯云 Token Plan`**：`130060` 确认 **`2027-01-07` 下线 `Kimi K2.7 Code`**；`140042` 确认 **`1214`/`1017` 3 折及多款折扣延至 `2027-01-08 12:00`**、`Hy4` 5 折延至 **`2027-03-31`**；⑤ **元旦节点到期**：百炼国内/国际新客 5 折（`01/01 00:00`）、千帆 `Mini ¥4.9`（`12/31 23:59`）、方舟 `ds-v4.1-flash-economy` 5 折（第三方库载 `12/30 23:59`）均已过截止日未见延期（千帆新客 5 折仍至 `01/14 23:59`）；⑥ **其他**：第三方汇总列出 `MiniMax M Plan` 大陆站 `Build ¥469 / Scale ¥1,299`（计费周期待官方核实）；**未检出新增未收录月付订阅** | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`（不调分、家数保持 `52+3` / `23`），同步 `README.md`、`docs/ttft-latency.md`、`docs/deals-and-risks.md` |

---

<a id="2026-12-31-复核"></a>

## 2026-12-31 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **跨年早间巡检 + `OpenCode Go 40 项` + `OpenKodo 10:30` + 百炼延期线索** | `2026-12-31 10:30` API + `ego-browser` 实查 [OpenCode API](https://opencode.ai/inference/go/v1/models) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [RouterPlus](https://routerplus.com/deepseek-pass/) · [CodingPass](https://codingpass.ai/pricing) *(注：Gemini App 返回 exit 13 无空闲会话槽)* | ① **`OpenCode Go` 实时 API**：目录由 **`42 → 40` 项**（`subq-savant-1.4/1.5` 仍 `$60/$240/$65`，`jev-1.16` 仍 `$10/$40/$15`）；② **`OpenKodo 10:30 CST`**：**标准 `9.0s / 267`**、总网关 `7.3s / 269`、Max `6.3s / 219`、Free `2.8s / 198`、**钱包 `0.6s / 276`**（无新故障）；③ **`RouterPlus` & `CodingPass` 实测**：RouterPlus 全三档仍暂停新购无 ETA（对比页更新日为 `Dec 30`）；CodingPass EN 仍为 `Go $10/$15`、`Plus $30/$40`、`Pro $100/$110`；④ **百炼延期线索（待核）**：搜索摘要称「AI 焕新季 / 云聚 AI」新客 5 折（Lite `¥19.5` / Essential `¥39.5`）或随元旦延至 `2027-03-31`，待控制台直连复核 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`，同步 `README.md`、`docs/ttft-latency.md` |
| **跨年午后巡检 + 辟谣百炼 `03/31` + 千帆/腾讯下线预告 + `OpenKodo 16:03`** | `2026-12-31 16:03` Gemini App + API 实查 [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [千帆文档](https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6) · [腾讯概览](https://cloud.tencent.com/document/product/1823/130060) | ① **辟谣百炼 `2027-03-31` 延期**：开发者文章中的 `03/31` 实为 `¥99/¥199` **轻量应用服务器**促销，**非 `Token Plan`**；国内/国际新客 5 折仍按 **`2027-01-01 00:00`** 截止；② **`百度千帆`**：新客 5 折 / 老客首续 6 折至 **`2027-01-14 23:59`**（`¥299.9` 加赠 `12%`），`Mini ¥4.9` 与企业赠积分今日 `23:59` 止，`deepseek-v4-pro-0813` 标 **`即将下线`**；③ **`腾讯云`**：`130060` 见 **`2027-01-07` 下线预告**（紧邻 `Kimi K3 / MiMo-V2.6-Flash`，待核）；④ **`OpenKodo 16:03 CST`**：**标准 `11.0s / 220`**、总网关 `7.6s / 230`、Max `7.1s / 245`、Free `2.1s / 196`、钱包 `0.7s / 244`（无新故障）；⑤ **无新未收录订阅**，`OpenCode Go`（`40` 项）无变动 | 同步 `data/scores.json` → `sync_scores.py`、`README.md`、`docs/ttft-latency.md`、`docs/deals-and-risks.md` |

---

<a id="2026-12-30-复核"></a>

## 2026-12-30 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **专项复核并重评 `CoralBricks`（`68 → 75 / 3.8★` · B 级）** | `2026-12-30 00:15` Gemini App + `ego-browser` 实查 [Subscriptions](https://www.coralbricks.ai/subscriptions) · [Trust](https://www.coralbricks.ai/trust) · [Privacy](https://www.coralbricks.ai/privacy) · [Models](https://www.coralbricks.ai/models) | ① **实查法人主体**：**`Coral Bricks AI Inc.`**（`/privacy` `2026-12-09` 更新），**SOC 2 Type II 观测期**、**无条件不训练**、**生产验证级 Org ZDR**（`No content + no metadata`）、GDPR/UK GDPR+DPA/SCCs、CCPA、72h 泄露通知；② **模型与协议**：`$9.99/月` 订阅内扩至 **`8` 款开源**（含 `DS V4.1 Flash` / `Abliterated` / `Ergo 1.0` / `Qwen4 35B A3B` + `Abliterated` + TTS/ASR）+ `Clef 2`（**核实澄清：`GLM 5.4` & `Abliterated` 仅在 PAYG/Flex，不在包月卡内**）；原生支持**三协议**（OpenAI Chat + Responses 异步 + Anthropic）+ CORS 直连 + 30m 零写入费缓存；③ **活动**：圣诞 PAYG 充值翻倍至 **`2027-01-10`**（精确 `$9.99→$19.98` / `$24.99→$49.98`）；学生大使推 5 人订阅降至 **`$8.99/月`**；④ **严格 `v1.1` 重评**：`26+14+9+7+10+9 = 75`（`杠杆 26` 严守 1 并发无限封顶、`透明 11→14`、`稳定 8→9`、`覆盖 7`、`生态 8→10`、`合规 8→9`） | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`（自动重排主榜与重绘 SVG），同步更新 `README.md`、`docs/coding-plans.md`、`docs/deals-and-risks.md` |
| **早间巡检 + 新增避坑 `EastRouter (58 / 2.9★)` + `OpenKodo 10:22` + `12/30` 节点** | `2026-12-30 10:22` Gemini App + `ego-browser`/API 实查 [EastRouter](https://www.eastrouter.com/pricing) · [About](https://www.eastrouter.com/about) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) | ① **新增避坑 `EastRouter`（`25+7+7+7+9+3 = 58 / 2.9★`·⚠️ 避坑）**：香港运营（未披露法人公司名）、`Starter $5/$20`（`5×`）/`Pro $99`（`6×`）/`Max $200`（`7×`），另推高风险 **`$4,999` 终身 `Gold Pass`**；实查 **`/privacy` 直接 `404`**、**竞品对比将 `OpenCode Go` 误写为 `$15`（实 `$200`）**、强制 Google 广告标签；② **`OpenKodo 10:22 CST`**：`Max 11.2s / 266`、总网关 `8.3s / 254`、标准 `6.7s / 253`、**Free 回落 `3.1s / 227`**、**钱包 `1.7s / 207`**（无新故障）；③ **`12/30` 节点**：腾讯云 `hy3` 如期下线无延期；华为云智能体个人版按计划推进；④ **临期确认**：阿里云百炼国内/国际新客 5 折 **`01/01 00:00`** 截止无延期、`OpenCode Go` `Jev 1.16` 5 折 **`12/31`** 截止无延期（API 仍 `42` 项） | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`52+3` 家**），同步更新 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md` |
| **晚间巡检 + `OpenKodo 17:54` + `WorkBuddy Hy4.1 flash` 限免** | `2026-12-30 17:54` Gemini App + API 实查 [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [WorkBuddy 公告](https://cloud.tencent.com/developer/article/2820324) | ① **`腾讯云 WorkBuddy`**：`Hy4 flash` 限免 `12/31` 结束，官方社区已确认首发接入 **`Hy4.1 flash` 并限免至 `2027-01-31`**；② **`OpenKodo 17:54 CST`**：**标准 `8.0s / 218`**、总网关 `7.7s / 218`、**Max 回落 `6.8s / 210`**、Free `4.6s / 211`、钱包 `1.6s / 266`（无新故障）；③ **无新未收录订阅**，`OpenCode Go`（`42` 项）、`RouterPlus`、`HIPS`、`无问芯穹`、`华为云`、`百炼` 均无 `12/30` 新公告 | 同步 `data/scores.json` → `sync_scores.py`、`README.md`、`docs/ttft-latency.md`、`docs/deals-and-risks.md` |

---

<a id="2026-12-29-复核"></a>

## 2026-12-29 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **早间全网巡检 + `OpenCode SubQ 2×` + `RouterPlus` 限购 + `Mistral` 安全事件 + `Kimi K3.2 Flash` API 上线** | `2026-12-29 10:40` Gemini App + `ego-browser`/API 实查 [OpenCode API](https://opencode.ai/inference/go/v1/models) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenDesign](https://open-design.ai/zh/pricing/) · [CodingPass](https://codingpass.ai/pricing) · [Kimi 文档](https://platform.kimi.com/docs/guide/kimi-k3-2-flash-quickstart) · [Mistral 报道](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html) | ① **`OpenCode Go` 实时 API**：**`subq-savant-1.4 / 1.5` 月额翻倍**（Go `$30→$60` / Plus `$120→$240` / Teams `$35→$65`，`zdr: false` 不变）；`12/28 UTC` 曾现多段上游故障（PayG/Free 最长 `7h25m`），已恢复（`1.6s · 239 tok/s`）；② **`RouterPlus DeepSeek Pass`**：`12/28` 起扩容**暂停 `$5/$10` 新购**（开放候补，存量续费正常），目前仅开放 `$50/月` Pass Max；③ **`Mistral Vibe` 重大安全事件**：披露 `2026-11-03 ~ 11-04` 创建的云端沙盒遭入侵，可能暴露 GitHub 源码/文件/密钥（官方称已控制下线，建议轮换凭据）；④ **`Kimi K3.2 Flash` 原厂 API 上线（`12/28`）**：`platform.kimi.com` / `api.moonshot.cn/v1`，统一价 **`¥2.00 / ¥0.04 / ¥2.00 / ¥8.00`** 每 MTok，强制思考 5 档（默认 `max`）；⑤ **`OpenDesign` 实时**：年终 4 折仍在滚动倒计时；`Kimi K3.2 Flash` Go `$80→$100` / Plus `$105→$130`，**新增 `Kimi K3.2 Flash Eco`**（Go `$140` / Plus `$190`）；⑥ **`OpenKodo 09:57 CST`**：**Max `10.8s / 257 tok/s`、标准 `8.0s / 267`、总网关 `7.8s / 267`、钱包 `0.9s / 286`、Free `2.2s / 144`**；⑦ **`12/30` 节点**：腾讯云 `hy3` 按期下线；华为云智能体个人版上线（免费/`¥39`/`¥98`/`¥198`/`¥898`）；⑧ **待核**：`HIPS` 首页改写 `"Anyone can sign up."` 但子页仍留邀请制文案 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`（保留分值不变，仅更新文案/预警/延迟/日志），同步 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/deals-and-risks.md` |
| **午后巡检 + 新增 `Malibu Unlimited (73 / 3.7★)` + `OpenKodo 13:53`** | `2026-12-29 13:53` `ego-browser`/API 实查 [Malibu Unlimited](https://malibu.tech/unlimited/) · [Plans](https://malibu.tech/plans/) · [Privacy](https://malibu.tech/privacy/) · [Terms](https://malibu.tech/terms/) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) *(注：Gemini App 返回 exit 13 无空闲会话槽)* | ① **新增收录 `Malibu Unlimited`（`29+15+8+5+11+5 = 73 / 3.7★`·B 级）**：新加坡运营（**未披露具体法人注册实体**，自标 `pre-1.0`）；**`$29/月/席`**（年付 `$290`、**`$1` 1 天试用**仅卡、最多 `5` 席、支持支付宝/微信/USDC/USDT），**单模型 `DS V4.1 Flash 1214`** 无月顶/无 5h 周锁（`8M` 加权全速单位/24h `~294M/天`，超额降慢车道 `200k–400k/hr`），`5` 并发、三协议兼容、日送 `250` 次免费模型，`-tee` 硬件隔离须另走 PAYG；官网 `12/17` 参考测速 `p50 2.28s / p95 3.55s / 241 tok/s`；② **`OpenKodo 13:53 CST`**：`Max 8.7s / 260`、`Free 7.8s / 267`、`总网关 5.8s / 272`、`标准 5.7s / 273`、`钱包 3.2s / 220`（无新故障）；③ **`OpenCode Go` 实时 API**：无新变动（仍 `42` 项，`subq-savant-1.4/1.5` 保持 `$60/$240/$65`） | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`51+3` 家**），同步更新 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md` |
| **`RouterPlus` & `Vercel Token Pass` 内部复核（维持分值，更新暂停新购范围）** | `2026-12-29 14:01` `ego-browser` 实查 [RouterPlus](https://routerplus.com/deepseek-pass/) · [Vercel Docs](https://vercel.com/docs/ai-gateway/token-pass) | ① **`RouterPlus DeepSeek Pass`**（维持 `79 / 4.0★`）：官网确认扩容期间**全三档（`$5 / $10 / $50`）均已暂停新购**（开放候补，无恢复 ETA；存量订阅正常使用与续费）；② **`Vercel Token Pass`**（维持 `85 / 4.3★`）：复核 `9` 个开源模型 ID（含 `zai/glm-5.4`）、默认 ZDR、单上游 `Wafer` 与 `$5/$20` 共享池无变动 | 仅更新文案预警（`data/scores.json` → `sync_scores.py`），分值与排序不变 |
| **晚间巡检 + `OpenKodo 18:58` + `华为云 12/30` 积分细则** | `2026-12-29 18:58` Gemini App + API 实查 [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [华为云公告](https://www.huaweicloud.com/notice/20261222142951623.html) · [MaaS 文档](https://support.huaweicloud.com/Token-plan-maas/tokenplan-maas-0001.html) | ① **`OpenKodo 18:58 CST`**：**`Free` 飙至 `15.1s / 257 tok/s`**、**`Max 11.4s / 290`**、总网关 `7.7s / 268`、标准 `7.2s / 267`、钱包 `4.3s / 252`（无新故障）；② **`华为云` `12/30` 智能体个人版细则补齐**：通用 `CodeArts + OfficeAce`，`¥39/800` · `¥98/2,000` · `¥198/4,000` · `¥898/18,000` 月基础积分 + 日赠积分（存量 `2027-01-10` 起升级）；另 `MaaS Token Plan 个人版`（`12/27` 更新）每日限量/每户每月限购 1 次，Pro `¥399/月`（`3.8 亿 Tokens`）；③ **`腾讯云` `Hy3`**：明日 `12/30` 按期下线无延期；④ **无新未收录订阅**，`OpenCode Go`（`42` 项）与 `RouterPlus` 主页无变化 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py`，同步 `README.md`、`docs/ttft-latency.md` |

---

<a id="2026-12-28-复核"></a>

## 2026-12-28 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **增量巡检 + 新增 `PGSGrove (81 / 4.1★)` + `Perch AI` 永久升级 + `OpenKodo 12/28`** | `2026-12-28 17:50` Gemini App + `ego-browser`/API 实查 [PGSGrove](https://api.pgsgrove.com/plan/) · [Usage Rates](https://api.pgsgrove.com/docs/usage-rates) · [Privacy v2.3](https://home.pgsgrove.com/privacy-policy) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [OpenCode API](https://opencode.ai/inference/go/v1/models) | ① **新增收录 `Phoenix Grove Systems (PGSGrove)`（`30+16+9+8+10+8 = 81 / 4.1★`·A- 级）**：美国马萨诸塞 LLC，**31 款开源全不锁档 + 最多 `10` 天 Rollover Bank + 超额每日 Flash 保底（`14M–270M/天`）+ `6–16` 并发**；`Taster $3.99`（`670M`）/ `Basic $12.95`（`2.7B`）/ `Pro $24.95`（`5.2B`）/ `Elite $50` / `Ultra $99` / `Canopy $195`（注：Flash 数字基于半价促销，无截止日；非全站 ZDR）；② **`Perch AI` 永久升级**：官方 subreddit 宣布 `Muse Glimmer 1.5` 付费免费不限量、Pro/Ultra **`DS 4.1 Flash 1214` 双倍月额改为永久生效**；③ **`OpenKodo 17:51 CST`**：**Max&Ultra 飙至 `8.3s / 194 tok/s`**、**钱包 TPS 跌至 `77 tok/s`**（`4.3s`）、标准 `5.0s / 223`、总网关 `5.1s / 222`、Free `4.9s / 158`（无新故障）；④ **`OpenCode Go` 实时 API**：`SubQ` 5 折 `15:59` 到期后 API 未变（仍 `42` 项，`1.4/1.5` 仍 `$30`）；⑤ **已到期窗口归档**：`12/28 07:45` OpenDesign 年终 4 折 · `09:00` 智谱 ZCode 圣诞二轮 · `15:59` SubQ API 5 折 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`50+3` 家**），同步更新 `docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md`、`docs/deals-and-risks.md` |

---

<a id="2026-12-27-复核"></a>

## 2026-12-27 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **早间巡检 + `Important` 精简 + `CodingPass` 辟谣 + 新增 `RouterPlus DeepSeek Pass (79 / 4.0★)`** | `2026-12-27 09:50` Gemini App + `ego-browser`/API 实查 [CodingPass EN](https://codingpass.ai/pricing)/[ZH](https://codingpass.ai/zh/pricing) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [RouterPlus](https://routerplus.com/deepseek-pass/) · [Terms](https://app.routerplus.com/pass/terms) | ① **精简 `README.md` `> [!IMPORTANT]`** 至 4 条核心速报（长日期清单下沉 `deals-and-risks.md`）；② **新增收录 `RouterPlus DeepSeek Pass`（`32+16+9+4+9+9 = 79 / 4.0★`·B+ 级）**：`EVO HQ Inc`（特拉华·YC，ZDR），`Pass $5`（`$125` 峰值额/`5` 并发/`60 RPM`/`6M TPM`）· `Plus $10`（`$260`/`10` 并发/`120 RPM`/`12M TPM`）· `Max $50`（`$1,500`/`20` 并发/`300 RPM`/`30M TPM`），**无 5h/周窗**（首购 24h 限 `20%`）、真实缓存价（`$0.006/M`），仅单模型 **`DS V4.1 Flash 1214`**，折自家超低 PAYG（`$0.04/$0.0008/$0.16`）约 **`3.33×–4.0×`**，新上线无 SLA、默认开 PAYG 扣预付余额；③ **`CodingPass` 双页实测辟谣**：EN/ZH 实时仍为 `Go $10/$15`、`Plus $30/$40`、`Pro $100/$110`（`18/27/33` 模型），未如旧缓存摘要所示涨价；④ **`OpenKodo` 实时状态**：标准 `3.6s` / 总网关 `3.7s` / Max `3.5s` / 钱包 `5.5s` / **Free 飙升至 `12.6s`**（`272 tok/s`），无新增故障；⑤ **`SubQ Savant`**：免费试用已于 `12/24` 结束，`1.4/1.5` 转付费（Go `$30`），Subquadratic API 5 折将于 **`2026-12-28 15:59 CST`** 到期 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`48+3` 家**），同步更新 `docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md`、`docs/deals-and-risks.md` |
| **晚间巡检 + 新增 `Regolo.AI (73 / 3.7★·待直连复核)` + `OpenKodo 20:55` + 跨年停服节点** | `2026-12-27 20:55` Gemini App + `curl` 实查 [OpenKodo JSON](https://openkodo.ai/api/public/status) · [Regolo.AI](https://regolo.ai/pricing/) · [OpenDesign](https://open-design.ai/zh/pricing/) · [UplinkSwitch](https://uplinkswitch.ai/) · [GreenPT](https://greenpt.com/changelog) | ① **新增收录 `Regolo.AI Core/Boost`（`26+12+10+6+9+10 = 73 / 3.7★`·B 级·待直连复核）**：意大利老牌云厂商 **`Seeweb`** 自有绿电机房，架构级 **ZDR** + GDPR/EU AI Act，`Core €39/月`（`600M` / 日 `20M`）· `Boost €89/月`（`1.5B` / 日 `50M`），含 `GLM-5.3/5.2`、`Qwen3.8-27B`、`Gemma 4`（本机 `ego-browser` 直连报 `ERR_CONNECTION_CLOSED`，缓存倍率/并发待复核）；② **`OpenKodo 20:55 CST`**：**`Free` 回落至 `1.4s / 188 tok/s`**（早 `12.6s`）、钱包 `2.8s / 210 tok/s`、标准 `4.2s / 236`、总网关 `4.1s / 234`、**`Max & Ultra 3.7s / 110 tok/s`（吞吐骤降）**；③ **新增活动与停服节点**：`OpenDesign` 年终 4 折至 **`12/28 07:45 CST`** · `Perch AI` `Muse Glimmer 1.5` 限免至 **`12/28 12:59 CST`** · `UplinkSwitch` 新年充值 **`+10%`** 至 `01/03 16:00 CST`（横幅 `Jan 2`） · `GreenPT` **`01/04`** 弃用 6 个旧模型 ID · `方舟` `GLM-5.3` `01/05 14:00` 停服 / `K2.8 Preview`&`DS V4 Flash` `01/06 14:00` 停服 · `腾讯云` `Kimi K2.7 Code` `01/07` 下线；④ **未收录复核**：`HIPS` 仍邀请制、`RouterPlus` 仍仅 `DeepSeek Pass`、`无问芯穹` 无公开月价、`Kimi K3.2 Flash` 原厂 API 仍未上线 | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外扩至 **`49+3` 家**），同步更新 `docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md`、`docs/deals-and-risks.md` |

---

<a id="2026-12-26-复核"></a>

## 2026-12-26 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **晚间定向复核：Vercel / OpenKodo / OpenCode / OpenScale** | `2026-12-26` 北京晚间 · [Pass 文档](https://vercel.com/docs/ai-gateway/token-pass#plans-and-multipliers) · [OpenKodo 价目](https://openkodo.ai/pricing) / [FAQ](https://openkodo.ai/docs/faq) · [OpenCode 免费目录](https://opencode.ai/docs/console/models/#free-models) · [OpenScale 日志](https://openscale.so/changelog) | ① [Vercel](./docs/deals-and-risks.md#vercel-token-pass-budget) 扩到 9 个 Pass ID，GLM 5.4 单用 `$75 / $150`，Kimi K3.2 Flash 仅 Gateway；节日组合截止统一为北京 `01/04 15:59`。② [OpenKodo](./openkodo-models.md#openkodo-2026-12-26-allowances) 新旧 Eco 分列，Hy4.1 共享；并发公示冲突，部分地区暂停新订阅；节日仅周重置。③ OpenCode Hy4.1 Free 不加 Go 额度，OpenScale Fast 1214 仍仅按量。 | SSOT 同步海外表/SVG；分值与家数不变。仅复核公开条款，无账号实扣或全榜刷新。 |
| **凌晨全网巡检 + 新增 `Oathbreaker AI (62 / 3.1★)` + `OpenKodo` 延迟回落** | `2026-12-26 01:10` Gemini App + `ego-browser`/API 实查 [Oathbreaker](https://oathbreaker.ai/pricing) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [CodingPass](https://codingpass.ai/pricing) | ① **新增收录 `Oathbreaker AI`（`17+15+9+7+9+5 = 62`·C 级）**：`Builder $20` / `Operator $100` / `Architect $200`（全模型会员 `7.5 折`、`1.33×–1.47×` 额度 + **永久每日约 `$1` 免费去审查 `DS V4.1 Flash 1214`**，充值永不过期）；② **`OpenKodo` 延迟明显回落**：钱包 `17.3→1.9s`、Free `8.6→2.6s`、标准 `9.5→5.8s`、总网关 `6.1s`、Max `11.1s`（新增 `12/25 20:09–20:15 CST` 局部降级 `6m`；维持 `48 / 2.4★`）；③ **`智谱 ZCode` 圣诞礼包**：`GLM-5.4` **`1 亿 Token`** 限时弹窗领取（二轮 `12/27 00:00`，用至 `12/28 09:00`）；④ **`CodingPass` 双页实查**：跨入 `12/26` EN/ZH 仍为 `Go $10/$15`、`Plus $30/$40`、`Pro $100/$110` | 按 SSOT 流程改 `data/scores.json` 并运行 `python3 scripts/sync_scores.py` 自动重绘两张 SVG 与 3 张主表（海外 **`47+3` 家**） |
| **早间增量巡检 + `Mistral Vibe Max` + `OpenKodo 3.5s`** | `2026-12-26 09:27` Gemini App + `ego-browser`/API 实查 [Mistral Pricing](https://mistral.ai/pricing/) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [CodingPass ZH](https://codingpass.ai/zh/pricing) | ① **`Mistral Vibe`** 新增 **`Max $74.99/月`** 档（不含税，`5× Pro` 用量 + 高峰优先/更快响应，含 Vibe CLI/IDE/Web 及 `Mistral 5 Flash/Nano`）；② **`OpenKodo`** 全面回落：标准 / 总网关 / Max&Ultra 均 **`3.5s`（`240 tok/s`）**、Free `1.8s`、钱包 `5.4s`（无新增故障，维持 `48 / 2.4★`）；③ **`CodingPass ZH`** 实查仍为 `Go $10/$15`、`Plus $30/$40`、`Pro $100/$110`；④ **`HIPS`** 确认仍为邀请制 | 按 SSOT 流程同步 `data/scores.json`、两张 SVG、3 张主表与 `docs/ttft-latency.md` |

---

<a id="2026-12-25-复核"></a>

## 2026-12-25 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **早间全网巡检 + `ego-browser`/API 实时核验** | `2026-12-25 10:04` Gemini App + [CommandCode Hy4.1](https://commandcode.ai/models/hy4-1-flash) · [OpenCode API](https://opencode.ai/inference/go/v1/models) · [OpenKodo JSON](https://openkodo.ai/api/public/status) · [CodingPass](https://codingpass.ai/pricing) | ① **无新未收录包月套餐或圣诞专属新折扣**；② **`CommandCode`**：`12/24` 上新 **`Tencent Hy4.1 Flash`**（`$0.07` 入 / `$0.003` 缓存读 / `$0.28` 出，`1.02M` ctx）；③ **`OpenCode Go`**：确认 `jev-1.14` 与 `jev-1.16` 同为 `Go $10 / Plus $40 / Teams $15`（`zdr: true`、`limited_regions: true`、`featured: false`）；④ **`OpenKodo` 仍未恢复**：标准 `9.5s / 234 tok/s`、Max&Ultra `13.3s / 216`、**钱包飙至 `17.3s / 112 tok/s`**、Free `8.6s / 246`，新增 `12/24 21:35–21:38 CST` `Muse Ember 1.1` 短时报错（维持 `48 / 2.4★`）；⑤ **`CodingPass` 双页实查**：EN/ZH 均维持 `Go $10/$15`、`Plus $30/$40`、`Pro $100/$110`（页顶标语与价卡仍冲突） | 同步更新 `README.md`、`docs/coding-plans.md`、`docs/ttft-latency.md` |
| **仓库轻量化架构重构（方案 A）** | `2026-12-25` `data/scores.json` + `scripts/sync_scores.py` | ① 建立单一评分源 [`data/scores.json`](./data/scores.json) 与零依赖 Python 渲染/体检脚本 [`scripts/sync_scores.py`](./scripts/sync_scores.py)（4 个函数，自动重绘两张 SVG 并校验 `README.md` 分数一致）；② 去除 `README` / `docs` 章节标题动态家数（改稳定语义锚点 `#overseas-plans` / `#domestic-plans` / `#overseas-extended`，保留全部历史兼容锚点）；③ 去重 `coding-plans.md` 与 `deals-and-risks.md` 冗余速报；④ 将 `12/19` 及以前历史日志折叠进 `<details>`；⑤ 清理误提交的 `.DS_Store` 并新增 `.gitignore` | 后续调分/增删只需改 `data/scores.json` + 跑 1 条命令，消除跨文件漏同步 |

---

<a id="2026-12-24-复核"></a>

## 2026-12-24 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenCode Go：套餐表、留存与中途加席** | `2026-12-24` [套餐表](https://opencode.ai/console/go) · [Go 文档](https://opencode.ai/docs/console/go/) | 现行表 34 款；Savant 1.4/1.5 不再按限免计算，两款均不训练，但留存 30 天，安全审查可延长。Teams 中途加席按剩余天数折算费用与额度（最低 $1）。 | 更新[完整矩阵](./docs/models-matrix.md#opencode-go-current)与免费入口；不把每款模型上限相加。 |
| **OpenKodo：1214 路由与并发** | `2026-12-24` [容量](https://x.com/OpenKodo/status/2135785774461382846) · [切换](https://x.com/OpenKodo/status/2135786899457679662) · [自部署灰度](https://x.com/OpenKodo/status/2135954561810698272) · [定价](https://openkodo.ai/pricing) | 供应商容量耗尽后，官方称 1214 已换线恢复；后续自部署仅灰度。官方拟降并发、未公布新值和日期。 | 个人三档公示仍为 5 / 15 / 30，并非可用性实测或端到端 ZDR 承诺。 |
| **CodingPass：Sonnet 5.6 档位冲突** | `2026-12-24` [价卡](https://codingpass.ai/zh/pricing) · [12/22 日志](https://codingpass.ai/changelog) | 价卡列 Go，日志仅列 Plus 起；两处均列 Opus 5.6 从 Plus 起。 | 不凭价卡保证个别 Go 账号可用，也不据日志判定已下架。 |
| **ChatGPT / Codex：Sound** | `2026-12-23`（官方发布日期）[功能说明](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) | 所有付费 ChatGPT 套餐在网页和桌面逐步获得声音生成；ChatGPT 需较高推理档，Instant 不支持。 | 这是订阅客户端功能，不是 API 权益；有用量限制，未公布新的独立额度。 |
| **新增收录 `Fireworks Nexus (66 / 3.3★)` + 智谱 `5.3-Flash` 5 折延期至 `2027-01-31` + QClaw 停服** | `2026-12-24 09:42` Gemini App + `ego-browser` 实查 [智谱概览](https://docs.bigmodel.cn/cn/coding-plan/overview) · [Fireworks Nexus](https://docs.fireworks.ai/nexus/plans) | ① **`Fireworks Nexus`（`66 / 3.3★`·C+ 级）**：美国大厂 `Fireworks AI` 独立编程路由订阅，`Pro $8/月` · `Team $10/席·月`（≤200 席），**全档 ZDR**，但 **`Pro/Team` 仅 `Nexus Auto` 路由（不可直选开源模型、旗舰需自备）且未披露美元原表**；按 6 维严评 **`20+11+10+6+9+10 = 66`**；② **`智谱 GLM`**：`GLM-5.3-Flash` 5 折正式由 `12/24` **延期至 `2027-01-31`**（系数 `1.15/0.28/4`，非高峰叠乘 `0.5×`）；③ **`腾讯 QClaw`**：今晨 `00:00` 按期停服（迁移/备份至 `2027-03-24`） | 海外在售扩至 **`44+3` 家**（§7 `31+1` 家），同步重绘 `assets/coding-plan-scores.svg`（`46` 行）及全仓文档 |
| **OpenCode Go 实时 API 补核** | `2026-12-24` [Go 模型接口](https://opencode.ai/inference/go/v1/models)（`42` 条） | ① **`step-5`**（`featured: true`、`zdr: true`）确认为 `Go $15 / Plus $60 / Teams $20`（对比用户旧缓存截图仍显 `$60 / 1,700 次`）；② 新增 **`subq-savant-1.5`**（`featured: true`），与降为 `featured: false` 的 **`subq-savant-1.4`** 同为 `Go $30 / Plus $120 / Teams $35`（`limited_regions: true`、`zdr: false`、`training: false`）；③ 补录 **`glm-5.3-fast`** 与 **`kimi-k3.1-pro-fast`**（`featured: false`、`zdr: true`）`Go $20 / Plus $80 / Teams $25` | 同步更新 `docs/coding-plans.md` 与 `docs/models-matrix.md`（不改总分 `89`） |
| **双轨 6 维评分细则校准（v1.1）** | `2026-12-24` 69 行 SVG 实测分布审计 | 保持两套权重不变（海外 `35+18+13+12+12+10` / 国内 `25+20+20+15+10+10`），仅补齐细则锚点：① 海外补全 `1.5×–2.5×` / `3×–4×` / `0–4` 断层与无限单并发封顶 `26`，新增 Prompt Cache 扣分，将短期新模型限免封顶 `2` 分，商业售卖数据合规封顶 `2` 分；② 国内启用低分档（`~1×` 杠杆 `8–12`、无缓存/缓存 `1:1`/`>64K` `4×` 跳档强制扣 `4–6` 分）以缓解 `62–85` 拥挤 | 更新 `README.md` 折叠评分说明 |
| **v1.1 定向复评 4 家失真项** | `2026-12-24` 两轨 SVG 原始拆分重算 | **`DeepRelay.ai`** `68→62`（`21+10+8+8+9+6`，缓存全扣 + `12–30×`）；**`联通云`** `69→63`（`11+15+11+12+8+6`，`~1×` + 倍率待核）；**`华为云 MaaS`** `68→61`（`11+15+8+12+8+7`，缓存 `1:1` 扣 `5` 分）；**`京东云 Token Plan`** `68→55`（`10+15+8+10+8+4`，无缓存 + `>64K` `4×` + 单 Key，落入 ⚠️ 避坑） | 同步重排 `README.md`、`docs/coding-plans.md`、`docs/ide-and-domestic.md` 及两张 SVG 看板 |
| **v1.1 全量严审剩余 9 家** | `2026-12-24` 其余 65 家逐条核对 | 保持 **`OpenCode Go (89·S)`** 不动；海外调整 6 家：**`NanoGPT Pro`** `74→68`、`Zed Pro` `73→67`、`Augment Code` `72→66`、`Plugsky` `68→65`、`UplinkSwitch` `66→64`、`TokenRouter.io` `61→58` *(⚠️ 避坑)*；国内调整 3 家（位次不变）：**`天翼云`** `73→70`、`摩尔线程` `70→67`、`科大讯飞` `69→67` | 同步重排 `README.md`、决策树、`docs/coding-plans.md`、`docs/ide-and-domestic.md` 及两张 SVG |
| **午间全网巡检 + `ego-browser` 实查 CodingPass** | `2026-12-24` Gemini App + [方舟](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-model-discount) · [腾讯](https://cloud.tencent.com/document/product/1823/140042) · [千帆](https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6) · [阶跃](https://platform.stepfun.com/step-plan) · [OpenDesign](https://open-design.ai/pricing/) · [CodingPass](https://codingpass.ai/pricing) | ① **方舟 Agent Plan**：新增 `kimi-k3.2-flash`（`12/23–01/05` 系数 `0.75`）、`glm-5.4` 8 折延至 `2027-01-31`；② **腾讯云 Token Plan**：`12/21–12/31 12:00` 深化降价（`glm-5.4` `6.5折` / `5.3-flash` `4折` / `k3.1-pro` `5.5折` / `k2.7-code` `8.5折`）；③ **百度千帆**：新增 `Standard ¥100`、`Lite` 原价 `¥39`、新客 5 折延至 **`2027-01-14`**、积分模式临时解除 `5h/7d` 上限；④ **阶跃星辰**：三档新增 `DS V4.1 Flash`、**`Pro ¥199` 售罄**、`step-5-preview`/`Router V1` 已下线；⑤ **OpenDesign Go**：上新 `Kimi K3.2 Flash`（Go `$80` / Plus `$105`）及 `Claude 5.6`；⑥ **OMP Pass**：`v19.8.1` 默认切自托管 `DS V4.1 Flash (1M)`；⑦ **CodingPass 实查澄清**：live 页仍为 **`33 models`、`Claude Sonnet/Opus 5.6`、Go `$10/$15` / Plus `$30/$40` / Pro `$100/$110`**（`changelog` 旧文滞后） | 同步更新 `docs/coding-plans.md`、`docs/ide-and-domestic.md` 与 `changelog.md` |
| **新增收录 `Alibaba Cloud Intl Token Plan (78 / 3.9★)`** | `2026-12-24` `ego-browser` 实查 [百炼国际文档](https://www.alibabacloud.com/help/en/model-studio/token-plan-personal-overview) | 新加坡区美元独立订阅：`Lite $6`（新客 `$3`）/ `Essential $10`（`$5`）/ `Standard $18` / `Pro $43`，月 `20K–200K Credits`（新客价至 **`2027-01-01 00:00 UTC+8`**），按 `v1.1` 严评 **`26+15+11+9+9+8 = 78`（B+ 级）**；`Grok Build` 维持 IDE 区不参评 | 海外在售扩至 **`45+3` 家**（§7 `32+1` 家），同步重绘 `coding-plan-scores.svg`（`47` 行）及全仓文档 |
| **`OpenKodo` 实时复评 `40 → 48 / 2.4★`（仍 ⚠️ 避坑）** | `2026-12-24` `ego-browser` 实查 [pricing](https://openkodo.ai/pricing) · [status](https://openkodo.ai/status) | 拆分为 **`21+8+2+8+6+3 = 48`**：定价页交互滑块、逐模型硬上限、`15%/30%` 窗与老户规则透明改善（`透明 2→8`），但 **`12/22–23` 48h 累计 `11h07m` `503` 故障、实时 TTFT 从 `1.8s` 恶化至 `9.7s`（`5.4×`）**、仍无公开法人实体且缺 Amex | 同步更新 `README.md`、`coding-plans.md`、`deals-and-risks.md`、`ttft-latency.md` 与 `coding-plan-scores.svg` |
| **晚间巡检 + 新增 `GreenPT Coding (68 / 3.4★)`** | `2026-12-24 17:34` Gemini App + `ego-browser` 实查 [GreenPT](https://greenpt.com/coding) · [OpenKodo status](https://openkodo.ai/status) | ① **新增收录 `GreenPT Coding (Pro Max)`（`21+13+10+6+9+9 = 68`·C+ 级）**：欧洲主权 AI（EU 托管/GDPR/ISO 27001/不训练），`/coding` 与 `/pricing` 均实查统一为 **`€60/月`**（`2.3 kWh/周`、无试用、`~3.5×`），覆盖 `glm-5.3-flash` / `ds-v4.1-flash-1214`；② **`OpenKodo` 晚间 TTFT 进一步恶化**：标准 `9.7→10.2s`、**Max&Ultra `7.2→14.1s`**、Free `7.8→13.5s`（总网关 `10.5s`）；③ **`UplinkSwitch`**：确认聊天模型增至 **`575` 款**、`Claude Degraded (94.2%)`；④ **`阶跃星辰`**：明确 `DS V4.1 Flash` 设 **`10%` 月 Credit 上限** | 海外在售扩至 **`46+3` 家**（§7 `33+1` 家），重绘 `coding-plan-scores.svg`（`48` 行）及同步全仓文档 |
| **补全 `GitHub Copilot` Base/Flex Credits 口径** | `2026-12-24` `ego-browser` 实查 [Copilot Plans](https://github.com/features/copilot/plans) | 补录 `Pro $10`（`Base $10 + Flex $5 = $15`，`1.5×`）、`Pro+ $39`（`$39 + $31 = $70`，`1.79×`）、`Max $100`（`$100 + $100 = $200`，`2.0×`）；维持 IDE 区追踪不入 6 维主榜 | 更新 `docs/ide-and-domestic.md` |

---

<a id="2026-12-23-复核"></a>

## 2026-12-23 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **早间实查：OpenCode 上新 `Kimi K3.2 Flash` / CodingPass 重评 `72→75` / CommandCode `Crux` 复活翻倍** | `2026-12-23 10:24` `ego-browser` 实查 [OpenCode Go](https://opencode.ai/console/go) · [CodingPass 定价](https://codingpass.ai/pricing) · [CommandCode Provider](https://commandcode.ai/docs/provider) | ① **`OpenCode Go`**：横幅官宣新增 **`Kimi K3.2 Flash` (`New`)**（Go `2,650 次/5h · $15/月` / Plus `10,600 · $60/月`），目录增至 **`33 models`**；② **`CodingPass`（`72→75 / 3.8★`·B 级）**：统一为首月优惠→次月常规价（Go `$10/$15` 年 `$150` `4×`、Plus `$30/$40` 年 `$400` `5×`、Pro `$100/$110` 年 `$1,100` `4.55×`），较 `12/18` 的 `$20/$50/$130` 明显回落，按 6 维上调 `杠杆 25→27`、`透明 12→13`（总分 `75`）；③ **`CommandCode`**：`crux-alpha:free` 复活并翻倍至 **`1,000 次/日`**，延期至 **`2027-01-05 08:00`**；`CommandCode-Session-Id` 强制要求已于今早 `08:00` 生效 | 同步更新 `README.md`、决策树、`coding-plans.md`、`deals-and-risks.md` 与 `assets/coding-plan-scores.svg`（`CodingPass` 上移至 `13.`） |
| **晚间复核：CommandCode `Claude 5.6` / 腾讯云 `hy3` 下线 / Kimi `k3.2-flash` / QClaw 停服** | `2026-12-23 18:35` Gemini App + `ego-browser` 实查 [CommandCode Opus 5.6](https://commandcode.ai/models/claude-opus-5-6) · [腾讯云公告 `2602`](https://cloud.tencent.com/announce/detail/2602) | ① **`CommandCode`**：上线 `Claude Opus 5.6`（`$4/$0.20/$20`，限 `Max $100` 起）与 `Sonnet 5.6`（`$2/$10`），目录 **`122 models`**（另注排障页与主文档 Session ID 时刻存在 `00:00 / 23:59 UTC` 冲突）；② **`腾讯云 TokenHub / Token Plan`**：`12/30 00:00` 下线 5 款旧混元模型，`hy3` 对个人版自动切 `hy4-flash`；③ **`Kimi Code`**：同步上线 `k3.2-flash`（`Plus+` 解锁 `1M` ctx）；④ **`腾讯 QClaw`**：今晚 `24:00` 按期停服，迁移 `WorkBuddy` 开放至 `2027-03-24` | 同步更新 `README.md`、`coding-plans.md`、`ide-and-domestic.md`、`deals-and-risks.md` |
| **OpenDesign / Kimi Code 定向补核** | `2026-12-23` 北京晚间 [OpenDesign 计费](https://open-design.ai/help/billing/#when-do-credit-limits-reset) · [Eco 1214](https://router.open-design.ai/models/deepseek-v4-1-flash-eco-1214/) · [Kimi 会员](https://www.kimi.com/code/docs/en/kimi-code/membership.html) · [原厂 API 定价](https://platform.kimi.ai/docs/pricing/chat) | ① OpenDesign 的适用订阅额度用完后，已存 API Wallet 余额可继续自动扣减，Auto top-up 关闭不阻止余额消费；独立 `deepseek-v4.1-flash-eco-1214` API 卡面价为现行 Standard 的 `5×`，不等于订阅实扣。② Kimi Code `k3.2-flash` 官方 `12/21` 发布，旧 Andante / 新 Plus 起，会员 Key 可接 Codex/OpenCode，均共用 `5h + 月额`；官方现明确旧档也取消周限；公共按量 API 尚未开放 | 更新 `README.md`、`coding-plans.md`、`ide-and-domestic.md`、`models-matrix.md`，保留历史及评分；未实测账单。 |

---

<a id="2026-12-22-复核"></a>

## 2026-12-22 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **CodingPass** | `2026-12-22` [定价](https://codingpass.ai/pricing) · [模型目录](https://codingpass.ai/models) · [额度表](https://codingpass.ai/usage-limits) · [官方日志](https://codingpass.ai/changelog) | Go 首月 $10、续 $15；Plus/Pro 限时 $30/$100、常规 $40/$110；目录 33 款，Sonnet 5.6 从 Go 起、Opus 5.6 从 Plus 起；支持支付宝。 | 订阅与共享限额分列，FAQ/价卡的锁价差异保留；更新主体，不改评分。 |
| **OpenCode Go / OpenKodo** | `2026-12-22` [Go 目录](https://opencode.ai/inference/go/v1/models) · [Sonnet](https://x.com/OpenKodo/status/2135290998188372368) · [Opus](https://x.com/OpenKodo/status/2135232989382803815) | 补 Kimi/GLM Fast 共享限额和回退规则；区分 OpenKodo Sonnet 全档可访问与 Opus 限时八折。 | 不将访问权等同于订阅内含或免费。 |
| **晚间全量实查：OpenCode Step 5 回调 / OpenKodo Team & 5.6 / Perch 5.6 / CommandCode Crux** | `2026-12-22 18:35` Gemini App + `ego-browser` 实查 [OpenCode Go](https://opencode.ai/console/go) · [OpenKodo API](https://api.openkodo.dev/api/public/plans) · [Perch AI](https://www.perchai.app/announcements) · [CommandCode](https://commandcode.ai/docs/provider) | ① **`OpenCode Go`**：`Step 5` 限时提额正式回调（Go `$60→$15/月` / `426 次/5h`，Plus `$180→$60/月` / `1,700 次/5h`），目录显示 `32 models`；② **`OpenKodo`**：官网横幅官宣 **`OpenKodo Team` `$29.9/席`** 上线，`Pro` 新增 **`claude-opus-5-6 ($40)` / `claude-sonnet-5-6 ($50)`**，**`muse-ember-1.1` 重回 `Go ($20)` / `Pro ($40)`**（档内 `7/12/20` 款）；状态页实时中位数提速至 **`1.8s / 279 tok/s`**；③ **`Perch AI`**：`12/21` 首日上线 **`Claude Opus 5.6 / Sonnet 5.6`**（`Opus 5.6` 留 30 天+人工审查），`1214` 免费无限已过 `12/22 12:59`；④ **`CommandCode`**：`crux-alpha:free` 已移除；⑤ **`字节方舟` / `百度千帆`**：方舟 `M4` 8 折到期恢复 `2.0`、`GLM-5.4` 8 折延至 `2027-01-31`；千帆双十二已过截止（`Mini ¥4.9` 至 `12/31`） | 同步更新 `README.md`、`coding-plans.md`、`deals-and-risks.md`、`ttft-latency.md` |

---

<a id="2026-12-21-复核"></a>

## 2026-12-21 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **早间复核：Perch AI 常规价修正 & `12/21` 截止核实** | `2026-12-21 09:40` Gemini App + `ego-browser` 实查 [Perch AI Pass 文档](https://www.perchai.app/docs/plans/unlimited-deepseek) · [Vercel 节日组合](https://vercel.com/docs/plans/pro-plan/holiday-bundle) | ① **`Perch AI`**：更正 **`Unlimited DeepSeek Pass`** 现行常规价为 **`$14.99/3天 · $29.99/7天 · $99.99/30天`**（原 `$69.99` 首发价已于 `11/30` 结束）；补注 `10M tok/min` + `60 RPM` 软限速（超额降优先级不阻断）及卡/支付宝/微信/稳定币支付；② 确认今日 **`12/21 23:59`** 百度千帆双十二与字节方舟 M4 8 折、明日 **`12/22 08:00`** Crux 限免与 **`12:59`** Perch AI 全档无限 `1214` 均未见临时延期；③ 未发现 `12/19–12/21` 全新未收录纯包月订阅 | 同步修正 `README.md` 与 `docs/coding-plans.md` |
| **OpenCode v2.6.6 客户端更新（订阅额度未变）** | `2026-12-21` 官方 [Changelog](https://opencode.ai/changelog?area=core%2Cdesktop%2Csdk%2Cterminal) 与 [v2.6.6 Release](https://github.com/anomalyco/opencode/releases/tag/v2.6.6) | ① `v2.6.6` 更新桌面会话侧栏、模型目录刷新、OpenCode Web/插件与终端/SDK；② 发布说明未宣布 Go 价格、模型共享额度或重置窗口变化；③ Google AI plan/native TUI 的默认模型行为变化仅适用于对应入口，不能外推到 Go 订阅。 | 同步更新 OpenCode 客户端版本说明；套餐价格、额度与账户可用性仍以套餐页/账户为准，未做账户级推断 |
| **晚间复核：CommandCode API 强制 Session ID 预警** | `2026-12-21 18:05` Gemini App + `ego-browser` 实查 [CommandCode Provider 文档](https://commandcode.ai/docs/provider) | ① **`CommandCode`**：自 **`2026-12-23 00:00 UTC`（北京 `12/23 08:00`）起**，`GOAT / Pro / Max` 调用聊天接口须带 **`CommandCode-Session-Id`**（或兼容回退头），缺失返 **`HTTP 400 session_id_required`**（不扣费；Decision/图像豁免）；② 确认现行 Boosted 额度（DS/GLM-5.3-Flash `$10/$100/$110`、GLM-5.3 `$10/$60/$70`、K3.1 Pro `$60/$70`、M3 `2×`）与 4 款限免无变化；③ 今晚 `12/21 23:59` 百度千帆双十二 & 方舟 M4 8 折均未见临时延期公告 | 同步更新 `README.md`、`deals-and-risks.md`、`coding-plans.md` |

---

<a id="2026-12-20-复核"></a>

## 2026-12-20 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **百度千帆接入 `1214` & 全仓一致性修复** | `2026-12-20 01:20` Gemini App + `ego-browser` 实查 [百度官文 `14063979`](https://cloud.baidu.com/article/14063979) · [CodingPass 中文定价](https://codingpass.ai/zh/pricing) | ① **百度千帆 Token Plan** 确认正式接入 `deepseek-v4.1-flash-1214`（双协议·限时闲时 5 折），解除待核；② **修复 `docs/coding-plans.md:89`** `OpenCode Go` 语法损坏（`$10/月`）；③ **对齐分值与配色**：`OpenKodo` 标题/合规表 `42→40`、`README.md` 国内决策树 `京东(66→68)`、海外决策树 `CP` 样式 `silver→bronze`；④ **清理旧文案**：`CodingPass` 警示框同步 `12/18` 早鸟结束、`models-matrix.md` 更新 `1214`、全仓与 `domestic-coding-plan-scores.svg` 旧数量 `41/41+3` 统一为 `43/43+3` | 全仓文字、价格、分值、决策树与双 SVG 完全对齐 |
| **后续公开状态补核：OpenDesign Eco / OpenKodo / Codex** | `2026-12-20` 官方公开页与官方社媒： [OpenDesign Eco](https://x.com/OpenDesignHQ/status/2134253683483578372) · [OpenDesign FAQ](https://open-design.ai/help/faq/) · [OpenKodo 恢复公告](https://x.com/OpenKodo/status/2134276856732143948) · [Codex reset tracker](https://nextreset.org/) | ① **DeepSeek V4.1 Flash Eco 1214** 确认为完整权重、未量化，Go 最高等效 **$220/月**；较低扣减倍率对应较低队列优先级，适合批处理，不作交互式故障兜底；② OpenKodo 曾公告 DDoS 后恢复，未证明所有模型线路均恢复；③ Codex 公开重置已被追踪器确认，但不代表具体账号或套餐额度到账。 | 不调整套餐评分、不推断 ZDR 或个人权益；后续仍需账户级/实时路由核验。 |
| **午间复核：Perch AI 免费无限 `1214` + `fal` 收购 Stencil Labs** | `2026-12-20 13:15` Gemini App + `ego-browser` 实查 [Perch AI 公告](https://www.perchai.app/announcements) · [Dealroom](https://dealroom.co/news/183124-fal-buys-stencil-labs-to-put-coding-agents-under-its-ai-video-tools/) | ① **`Perch AI`**：`12/19` 公告**全档（含 Starter 免费）无限畅用 `DS V4.1 Flash 1214`**，截止北京 **`12/22 12:59`**（`12/21 23:59 ET`，CLI `/model promo-model`）；Pro/Ultra `2×` 限额（`+$75/$225`）明确至 **`12/31`**；② **`OMP Pass`**：确认 **`fal` 于 `12/17` 收购母公司 `Stencil Labs`**（`omp` CLI 保持独立）；③ 复核 `12/21` 百度千帆双十二与字节方舟 M4 8 折明日截止（未见延期）；④ 排查国内按量线索 `共绩算力`（非固定月包，暂不入主榜） | 同步更新 `README.md`、`deals-and-risks.md`、`coding-plans.md` |

---

<details>
<summary><b>📦 展开历史归档：2026-12-01 至 2026-12-19 完整复核日志（已折叠，保留全部原始记录）</b></summary>

<a id="2026-12-19-复核"></a>

## 2026-12-19 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **Token Pass：基础档与节日组合分开核算** | [额度矩阵](https://vercel.com/docs/ai-gateway/token-pass#plans-and-multipliers)、[节日条款](https://vercel.com/docs/plans/pro-plan/holiday-bundle) | 只用 1214：完整账期基础档 $50，固定 5h 最多等效 $10；Plus $100，无 5h 限额。组合首月 $10，保留 Pro 与基础档则续费 $25。 | [购前对照](./docs/deals-and-risks.md#vercel-token-pass-budget)；不因节日促销改变长期评分。 |
| **Skydive：限时桌面权益** | [OpenAI Help](https://help.openai.com/en/articles/20001753-skydive-holiday-promo) | 符合条件的 Plus / Business Standard 首次使用后每 7 天最多 60 分钟，至北京时间 2027-01-03 02:00。 | 单独计时，不是 Codex 全局额度重置。 |
| **新增收录：Vercel Token Pass (`85 / 4.3★`·A 级，空降海外第 2)（`42+3 → 43+3`）** | `2026-12-19 08:00` `ego-browser` 实查 [Token Pass 官网](https://vercel.com/docs/ai-gateway/token-pass) 与 [Models & Routing](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing) | 确认已升级为 **Hobby / Pro 均可用两档**：**Token Pass `$5/队·月`**（`GLM 5.3 $100 (20×)` / `DS 1214·1017 $50 (10×)` / `K3·K3.1·Ergo·GLM 5.3 Flash $25 (5×)`，固定 `5h` 窗 `20%`）与 **Plus `$20/队·月`**（全线翻倍、**无 `5h` 窗**）；默认严格 **ZDR**（豁免 `$0.10/1K req` 费）+ 硬封顶 Scoped Key（`429/403`）。按 6 维严评 **`32+16+10+7+10+10 = 85 / 4.3★`**（扣分点：仅 8 款开源无闭源旗舰、单上游 `Wafer`、缺长期履约样本） | 海外在售扩至 `43+3`（第 7 节 `30+1` 家），同步更新决策树、`ttft-latency.md` 与 `assets/coding-plan-scores.svg`（`45` 行） |
| **CodingPass 严格重评：`78 → 72 / 3.6★`（B+ → B-）** | `2026-12-19 20:26` `ego-browser` 实查 [pricing](https://codingpass.ai/pricing) · [changelog](https://codingpass.ai/changelog) | ① **早鸟价提前一周结束**（原定 `12/25`，`12/18` 已切换）：老订户锁价，新购 `Go` 改为首月 `$10`、次月起 `$20/月`（`$60` 池跌至 `3×`、开源 `2×`），Plus/Pro 维持限时 `$30/$100` 但 Regular 牌价上调至 **`$50/$130`**；② **`deepseek-v4.1-flash` 全档升级至 `1214` checkpoint**。按 6 维严评扣 `杠杆 -4` + `透明 -1` + `稳定 -1` = **`25+12+9+12+11+3 = 72 / 3.6★`** | 同步更新主榜、决策树、models-matrix、deals-and-risks 及 `assets/coding-plan-scores.svg`（`CodingPass` 移至 `17.`，其余平台不动） |

---

<a id="2026-12-18-复核"></a>

## 2026-12-18 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **双轨 6 维评分重审与分值对齐** | `2026-12-18 10:30` Gemini App + `ego-browser` 联合复核 | ① **5 项重审调分**：**`CodingPass`（`80→78`）**因实体空白、`SOC 2: not yet` 及默认开 OAI 像素严扣合规分；**`CommandCode`（`72→71`）**因 `SubQ`（唯一支持 ZDR 限免）已于 `12/17 16:00` 移除；**`Plugsky`（`70→68`）**因官网 `/pricing`（24/48 并发·1,500/5,000 RPM）与 `/flat-rate-ai-api`（10/16 并发·600/1,200 RPM）直接矛盾；**`OpenKodo`（`42→40`）**因 24h 内 5h/7d 窗口三改且 `Ember 1.1` 转仅钱包；**`京东云 Token Plan`（`68→66`）**因各档 Credits 与限流细节仍 `🔍 待核`。② **修复 §4 旧分残留**：`docs/coding-plans.md` §4 `Ollama Cloud (82→78)`、`Kilo Pass (82→78)`、`Synthetic (80→77)` 统一对齐现分 | 同步更新主榜、决策树及双 SVG 图 |
| **新发现：中国电信 `TeleAI` 限时包 & 排除警示** | `2026-12-18` `ego-browser` 实查 [teleai.com.cn](https://www.teleai.com.cn/) | 新增 **`TeleAI` `Xing4.1-Preview` 限时福利**（`¥9.9/3亿`、`¥19.9/9.9亿 Tokens`，`12/16–12/31`，独立于星辰 TokenHub 月包，归入限时低价速查）；将高客单 **`Standard Thinking`**（`$149/7天`·`$549/30天`）与仿官方套壳 **`DeepSeek V4 Hub (deepseekv4pro.com)`** 列入第 7 节排除/黑箱警示 | 保持常驻月包评分纯净度，同时提示高性价比限时资源包 |
| **下午核查：京东云恢复 `68` + FPT 赠金 + Yolo-Auto/Vora 核验** | `2026-12-18 16:00` Gemini App + `ego-browser` 实查 | ① **`京东云 Token Plan`（`66→68`）**：实查 [pricing](https://docs.jdcloud.com/cn/jdaip/pricing) 与 [limits-and-faq](https://docs.jdcloud.com/cn/jdaip/limits-and-faq) 解除待核，补齐个人 4 档（`¥69–¥999` / `17,250–249,750 Credits`、`60 RPM`、1 个 Key），同时标明**不支持缓存命中且长输入 `>64K` 全量 `4×` 跳档**；② **`FPT Token Factory`**：[日本节点](https://factory.fpt.ai/models/deepseek-v4.1-flash-1214) `DS 1214` 限时 5 折（`$0.14/$0.60/M`）+ Starter 充 `$5` 赠 `$20` 记入活动速查；③ **`Yolo-Auto`** 实查全档 `Purchases paused`，**`Vora Compute`** 实测仍超时待核，均列入 §7 排除说明 | 同步更新国内榜、`domestic-coding-plan-scores.svg` 与活动页 |
| **新增独立入口：全量 44 海外 + 23+1 国内 TTFT 延迟速览** | `2026-12-18 18:45` Gemini App + `ego-browser` 实查 | 新增 [docs/ttft-latency.md](./docs/ttft-latency.md) 并在首页顶部挂链，扩展至全量 **44 海外 + 23 国内 + TeleAI 限时包**：严格区分 **TTFT vs TPS** 与 **订阅池 vs 按量 API**，实查 `openkodo.ai/status` 中位数（`2.1–2.3s`、`175–205 tok/s`）及 `Dec 17–18` 1h55m 故障，补入 `ProviderBench`（`Chutes` 均值 `2.44s` / `60.9 tok/s`）、`TrustedRouter`（`CoralBricks` `1,277ms` 仅 1 样本）、`Canopy Wave`（按量压测 `P50 3.77s`）、`OpenCode Go`（`P50 6.7s / P95 51.8s`）、`OpenDesign`（`1.95–12.8s`）、`CommandCode`、`Antigravity` 异常故障、`七牛云` AIPerf 前 5 等实测/反馈；其余无公开实测均标 `🔍 无公开 TTFT` | 独立入口全量覆盖，不改动双轨评分 |
| **新增收录：OMP Pass (`71 / 3.6★`·B- 级)（`41+3 → 42+3`）** | `2026-12-18 22:40` `ego-browser` 实查 [pass.omp.sh](https://pass.omp.sh/) 与 [Stencil Privacy/Terms](https://stencil.so/legal/privacy) | 补录 `Stencil Labs, Inc.`（`oh-my-pi / omp` Rust Agent 生态）旗下 **`OMP Pass`**：3 个月付折 Core `$9.89/月`（`$60`）/ Pro `$49.89`（`$350`）/ Max `$98.99`（`$1,000`），覆盖 **`Gemini 4 Neon` + `DeepSeek V4.1 Flash`（自建 ZDR `400+ tok/s`）+ `Opus 5.5` + `Astra 6.3`**，含 `Spotlight`（省 41% 工具 token）；同时按 6 维扣去**无外部 API（锁死 `omp` CLI）**与**全站默认允许用代码/输入训练（需手动 Opt-out）**，定分 **`71 / 3.6★`** | 海外在售扩至 `42+3`（第 7 节 `29+1` 家），重绘 `assets/coding-plan-scores.svg` 至 `44` 行 |

**权益与条款边界核对**（不据此重排双轨榜单）：

| 平台 | 已核实 | 订阅边界 |
| :--- | :--- | :--- |
| **Mistral Vibe** | [12/17 发布说明](https://mistral.ai/news/mistral-5/)：全部付费 Vibe 用户可试用 Mistral 5 Flash 与 Nano。 | 同一公告中的 API 输入／输出价为按量报价，不是月费赠额；未公布两款预览各自的包月用量。 |
| **Google Antigravity** | [网页入门](https://antigravity.google/docs/getting-started/)区分两种入口：Remote Agents 在 Google 云端运行，个人账号需 AI Pro 或 Ultra；Remote Control 连接已有本地 App 或 CLI。 | 本地连接与付费云端任务不是同一权益；网页入口不代表额度重置，也不是通用推理 API。 |
| **OpenCode Go** | [v2.6.3](https://github.com/anomalyco/opencode/releases/tag/v2.6.3)恢复桌面会话首页及实验性 MCP Apps。 | 发布说明没有宣布扩容。[Go 套餐页](https://opencode.ai/console/go)仍列基本档每月 10 美元、模型共享限制。 |
| **OpenKodo** | [使用条款](https://openkodo.ai/legal/terms)允许独立开发者本人代客户做项目，不允许多人共用个人账号或密钥、分发密钥或经营公开或收费中转。 | 将个人计划的调用上限除以团队人数，不能得到合法的多人席位价格。 |

---

## 2026-12-17 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **海外新增 `CheapestInference (80)` & `Plugsky (70)`（`41+3`）** | `2026-12-17` `ego-browser` 官网与隐私页实查 | ① **`CheapestInference`**（`80 / 4.0★`·A- 级）：旧金山实体、自有开源集群内存 ZDR + SOC 2 Type II + ISO 27001，按每日固定 8h 时段无限 Token（Core `$22–$26`/Frontier `$71–$80`/Flagship `$199–$220`、锁价只降不涨，单 Key 限 1 并发）；② **`Plugsky`**（`70 / 3.5★`·B- 级）：美国特拉华实体，Builder `$60`/Scale `$120` 无月限+高并发，但实际底层仅 `Nemotron 550B / MiniMax 428B / Mistral 1T`；另核查 `Vora Compute` 超时待核、`Helmcode`（`€399/月`）与 `Giotto.ai` 排除 | 海外轨道含 `ClinePass` 停售归档共 `41+3`（第 7 节扩至 `29` 家），同步重绘 `assets/coding-plan-scores.svg`（`42` 行） |
| **国内新增 4 家主力（`19 → 23` 家）** | `2026-12-17` `wmpeng/codingplan` 12/16 快照 + 官网汇总核验 | 补录 **`字节·方舟 Agent Plan`（`82`·A 级）**（4 档 AFP `¥40–¥1,000`，M4 8 折至 `12/21`）、**`国家超算互联网 Token Plan`（`79`·B+ 级）**（特惠 `¥30–¥764`，双协议 19 款）、**`优云智算 Coding Plan`（`74`·B 级）**（`¥49.9–¥499` 日 0 点刷新 + 永久按量包）、**`京东云 Token Plan`（`68`·C+ 级，细则 `🔍 待核`）**；`TaoToken` 与 `移动云` 列入排除说明 | 国内轨道扩至 `23` 家，同步重绘 `assets/domestic-coding-plan-scores.svg`（`23` 行）与国内决策树 |
| **2026-12-17 已收录平台实时更新** | `2026-12-17` 官网与公开接口实采 | ① **`OpenCode Go`**：`/console/go` 英文表正式标出 `DeepSeek V4.1 Flash 1214 New`，`Step 5` 移除 `New`；② **`OpenDesign`**：主横幅与卡片确认 `1214` Go `$140` / Plus `$190`；③ **`CommandCode`**：`glm-5.3` 调为 `$10/$60/$70`、`kimi-k3.1-pro` 调为 `$60/$70`、目录 `120 → 118`，`subq-savant-1.4:free` 于今日 `16:00`（北京）截止；④ **`百度千帆`**：双十二延至 `12/21 23:59`；**`讯飞星辰`**：公告 `M2.5 / Spark-X2-Flash` `12/16` 下线（`🔍 待核`） | 主榜、模型矩阵与时间线同步更新 |
| **OpenKodo · 购买限制** | 12/17 北京时间 [13:00 支付](https://x.com/OpenKodo/status/2133426976715325825) · [14:28 新用户](https://x.com/OpenKodo/status/2133449284045713689) | Amex 付款已暂停；中国新用户限制为预告，未公布生效时间 | [购买与续订提醒](./docs/coding-plans.md#34-openkodoopenkododev-避坑观察恢复评分-42--21)区分现有用户与到期重开，补充 Ember 钱包计费与速度说明；不改变评分及额度 |
| **ClinePass 停售** | 12/17 复核 [Cline 公告](https://cline.bot/) · [官方时间表](https://docs.cline.bot/joining-replit#timeline) | 自 2026-12-16 停止新购、自动续费和积分充值；存量订阅与积分至 2027-01-15，届时登录与账户面板停用 | 移出在售梯队、选型树，原 `$9.99/月` 和 `72 / 3.6★` 仅作[历史记录](./docs/coding-plans.md#clinepass-archive)。开源客户端仍可接入其他提供商 |

---

## 2026-12-16 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo · 窗口再调整** | 12/16 晚间 [计费页](https://openkodo.ai/docs/billing) · [公告](https://openkodo.ai/announcements/plan-upgrade-2026-12) | Lite / Go / Pro 的 5h、7 天改为月池 `15%`、`30%`。Go 旧规 `$100 / $25 / $50` → 早间快照 `$120 / $20 / $30` → 新规 `$120 / $18 / $36`（月 / 5h / 7 天） | `1017` 和 `1214` 共用；[隐私表](https://openkodo.ai/docs/privacy)列两端内容 0 天，不作实测背书。存量生效条件见[套餐说明](./docs/coding-plans.md#34-openkodoopenkododev-避坑观察恢复评分-42--21) |
| **OpenDesign · 1214** | 12/16 晚间 [定价](https://open-design.ai/zh/pricing/) · [倍率](https://open-design.ai/model-credits/) | 限时 `0.42×`，Go / Plus 月等效 `$140 / $190`；谷价活动周等效 `$71.43 / $95.24` | 共享池、重置时间不变；帮助页仍列 `0.5×`，活动起止与账户实扣未核。本次两平台均不调整评分 |
| **定向 `ego-browser` 补核 `🔍 无法核实` 项** | `2026-12-16 18:45` `ego-browser` 直采 | ① **`OpenScale Unlimited`**（`openscale.so/unlimited` & `/docs/data-retention`）100% 复核：Lite `$29`/Plus `$59`/Pro `$119`/Crew `$239`（首周 `$6/$12/$24/$48`，并发 `2/4/8/16`，Private+ZDR 零存储）；② **腾讯云 `140042`** 确认优惠活动 1（含托管 `1017` 3 折、`GLM-5.3` 4 折等）已于 `12/16 12:00` 到期，托管 `1214` 3 折与 `K2.8 Preview` 8 折持续至 `12/31 12:00`；③ **`MiniMax M Plan`**（`platform.minimaxi.com`）确认 `Go/Explore(3×)/Build(12×)/Scale(33×)` 四档均含 `M4/M3.1 Flash/DS V4.1 Flash`，`Scale` 无 5h 限流（国内 `Build/Scale` 人民币价仍需登录控制台） | `README.md` 已将腾讯云 `12/16 12:00` 窗口更新为已到期；无付费 Key 的后端 `DS 4.1 Flash` 隐式路由保持严谨「待实测」口径 |
| **晚间全渠道核实与仓内一致性修复** | `2026-12-16 18:30` Gemini App 全渠道复核 | ① **实时差异更新**：`OpenKodo` 公开接口降至 **`45` 款**（`GLM-5.3 FlashX` 与 `Muse Ember 1.1` 均已移除）；`OpenDesign` 官网定价卡片 `1214` 显示 `Go $140 / Plus $190`；`Perch AI` 官网横幅标明 **`DS V4.1 Flash 1214 is live`** 并增售 `$69.99/30天` Unlimited DS Pass；`Standard Compute` 增记 `Starter $19` 档及 `standardcompute.cyou`；`OpenCode Go` 注明 `/console/go` 展示名仍标 `1017`、接口返回 `38` 个 ID。② **仓内修复**：修复 `README.md` 与 `openkodo-models.md` 失效锚点，统一第 7 节锚点为 `27-家`，并同步 `OpenCode Go (89)` / `OpenDesign (82)` / `CodingPass (80)` / `CommandCode (72)` / `FreeBuff (54)` / `DeepAI (50)` 在分文档中的旧分残留 | 全仓交叉一致性对齐，无新分值变动（SVG 保持 `41` 行） |
| **补录 DevPass (`71`)（`39+2 → 40+2`）** | `2026-12-16` `ego-browser` 实查 [devpass.llmgateway.io](https://devpass.llmgateway.io/pricing) | 新增 **`DevPass (by LLM Gateway)`**（`71 / 3.6★`·B- 级，美国 `Polar Lights LLC`，Lite `$29`/Pro `$79`/Max `$179`，**`2×` 额度 + 最高 50% 结转 + 14 天 `<10%` 自助退款** + `eu.llmgateway.io` EU 端点/`No AI training`；限白名单编码工具且旗舰周限 `10–15%`）；另排查 `Featherless`（Chat 禁编码 Agent）与 `Awan LLM`（仅 Llama 3/3.1）列为排除 | 海外轨道扩至 `40+2`（第 7 节扩至 `27` 家），同步更新决策树与 `assets/coding-plan-scores.svg` |
| **补录 Standard Compute & Canopy Wave（`37+2 → 39+2`）** | `2026-12-16` `ego-browser` 官网实查 | 新增 **`Standard Compute`**（`73 / 3.7★`·B 级，挪威 `Standard Compute AS`，Economy `$39`/Standard `$89`/Pro `$249`、`0%` 附加费无 5h/周窗、内存 ZDR + EU/US 区域规则，本质 `1×` 算力预算）与 **`Canopy Wave`**（`68 / 3.4★`·C+ 级，双 SOC 2 + 冰岛/加拿大 ZDR，Unlimited* 50M `$15.99/月` 超额无限低速，但包月池锁死旧代 `Kimi K2.6 / MiniMax M3`、Coding `$30` 加 `GLM-5.2`） | 海外轨道扩至 `39+2`（第 7 节扩至 `26` 家），同步更新决策树、免卡试用速查及 `assets/coding-plan-scores.svg` |
| **新增 7 家包月方案（`30+2 → 37+2` · 含 ChainLLM 迁入校准）** | `2026-12-16` 官网与隐私页实时核验 | 将原 ChainLLM 迁入的 7 家按海外 6 维体系正式评分入榜：**`OpenScale Unlimited`**（实时核验官网 Lite 为 **`$29/月`** 非 `$39`、`75`）与 **`Perch AI`**（`$10/月`、`75`）并入 B 级；**`CoralBricks`**（`$9.99` 单并发、`68`）、**`DeepRelay.ai`**（`$0.99/$4.99` 缓存全额扣倍率、`68`）、**`Cindy`**（`1:1` 8 折月卡、`66`）、**`UplinkSwitch`**（`66`，`2×` 月包 `Plus $10→$20` 至 `Ultra $250→$500` 实际有效，需从英文 `#pricing` 或 `/console/billing?buy=plus` 进入，中文 `/zh` 隐藏入口且银行卡默认勾自动充值）入 C+ 级；**`TokenRouter.io`**（`$29` 0 Token BYOK 路由、`61`）入 C 级 | 海外轨道由 `30+2` 扩至 `37+2` 并重绘 `assets/coding-plan-scores.svg`；同步修正 `OpenScale Lite` 现价（`$29/月`）、补全 `UplinkSwitch` 直达购买链接，并标注 `Perch AI` Ultra `Fable 5.2` 30 天保留含人工审查 |
| **OpenKodo** | 12/15 [套餐公告](https://openkodo.ai/announcements/plan-upgrade-2026-12) · 12/16 10:12（北京）[接口](https://api.openkodo.dev/api/public/plans) | Lite / Go / Pro 月上限 `$60 / $120 / $250`，5h `$10 / $20 / $40`，7 天 `$15 / $30 / $60`；FlashX 移除（`47 → 46`），Ember 1.1 仅钱包 | 老订户默认下次月度重置切换；Max / Ultra 停新购，存量可续订并有到期后 7 天宽限。[新限额与旧实测](./openkodo-models.md)分列 |
| **OpenCode Go** | 12/16 [套餐表](https://opencode.ai/console/go) · [接口](https://opencode.ai/inference/go/v1/models) | 英文表 31 款含 Ember 1.1 Free；接口另列 `featured: false` 的 Fast。标准 / Fast 均为 `1214`，Go 单用月等效 `$100 / $20` | 同池不叠加；Go Plus `$200 / $80`、Teams 每人 `$105 / $25`。Console Free 独立核对 |
| **OpenDesign** | 12/16 [额度规则](https://open-design.ai/help/billing/#when-do-credit-limits-reset) | Go 的标准 / Eco 单用月等效 `$120 / $220`、7 天 `$30 / $55`；Plus 为 `$160 / $290`、`$40 / $74` | 7 天从激活起算；Plus / Pro / Max 可自动扣剩余旗舰额度，不等于自动充值；Eco 版本待核 |
| **CommandCode** | 12/16 [Provider API](https://commandcode.ai/docs/provider) · [限免](https://commandcode.ai/docs/resources/pricing-limits) | 更正 `$1` Go 权限：另有余额仍不可用 API。SubQ 每日 `1,000` 至 `12/17 16:00`，Crux 每日 `500` 至 `12/22 08:00`（北京） | 标准 Flash 模型卡列 `1214`，不外推至 Ultrafast。SubQ 与 Crux 的 ZDR 支持不同 |
| **ClinePass** | 12/16 [订阅文档](https://docs.cline.bot/getting-started/clinepass) | `15` 个 ID；GLM 5.2、Kimi K2.6 / K2.7 Code、DeepSeek V4 Flash 已停。5h 滚动，周 / 月按自然周期 | `2–5×` 指相较标准 API 的用量；未确认无后缀 Flash 版本、具体限额或统一 ZDR |
| **腾讯云个人通用 Token Plan** | 12/16 [活动](https://cloud.tencent.com/document/product/1823/140042) · [积分](https://cloud.tencent.com/document/product/1823/133811) | 更正上期 `12/15` 截止记录：托管 `1017` 3 折至 `12/16 12:00`；托管 `1214` 3 折及 Kimi K2.8 Preview 8 折至 `12/31 12:00`（北京） | 原厂直供 `deepseek/deepseek-flash` 同为 `1214`，不套托管优惠 |
| **百炼 / MiniMax** | 12/15 [百炼](https://help.aliyun.com/zh/model-studio/token-plan-product-updates) · [MiniMax](https://x.com/MiniMax_AI/status/2132779897022206190) | 百炼个人 / 团队新增 `1214`，夜间限时 5 折；MiniMax 确认全档自部署 `1214` | 按量 API 时段与套餐分开；不推断旧 ID 已全量迁移，详见[版本矩阵](./docs/models-matrix.md#-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-16) |

---

## 2026-12-15 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（`46 → 47` 款 · 维持 `42 / 2.1★` 避坑观察）** | `2026-12-15 10:35`（[api/public/plans](https://api.openkodo.dev/api/public/plans) + 真实 Key 实测） | ① **`08:52` 新上 `deepseek-v4.1-flash-1214`**（`$0.30 / $1.20 / $0.006`，谷时 `$0.15/$0.60`，Lite `$40` / Go `$100` / Pro `$250` / Max&Ultra 无单帽，实测非谷时 `0.98×`）；② **`gpt-6.3-astra` 翻倍涨回 `10.00×`**（半价窗口到期，实扣 `464 → 4,640 μ$`，等效 `$80/$400`）；③ **`plan_promo`（Max 20% off）接口变为 `None`**；④ `gpt-6-luna` 仍 `404`、`muse-ember-1.1` 仍 `0 micros` | 已同步 [openkodo-models.md](./openkodo-models.md) 与 [README.md](./README.md)，维持 `42 / 2.1★` 避坑观察 |
| **补充收录 ClinePass（`72 / 3.6★` · B- 级）** | `2026-12-15 18:10`（[cline.bot/cline-pass](https://cline.bot/cline-pass)） | 新增收录 `Cline Bot Inc.` 官方开源模型订阅 **`ClinePass`（`$9.99/月` 另收手续费）**：涵盖 GLM 5.3/5.2、Kimi K3/K2.7、DS V4 Pro/Flash、MiniMax M3、MiMo、Qwen，采用 5h/周/月滚动窗口并支持导出 OpenAI 兼容 Key；严格按海外 6 维标尺评为 `72`（`25+11+11+9+9+7`），精确倍率表与统一 ZDR 标 `🔍 待核` | 已同步更新 [README.md](./README.md)、[coding-plans.md](./docs/coding-plans.md)、[deals-and-risks.md](./docs/deals-and-risks.md) 与 [coding-plan-scores.svg](./assets/coding-plan-scores.svg) |
| **12/15 下午复核与全仓排版/锚点校准** | `2026-12-15 15:22`（实时接口 + 全仓一致性巡检） | ① 实采确认 **OpenKodo** 维持 `47` 款、`plan_promo: None`，**OpenDesign** `Year-End Sale` 在售，**CommandCode** `ember` 限免仍在页内；② 修复 [README.md](./README.md) 与 [coding-plans.md](./docs/coding-plans.md) 中 `22/28 → 29+2` 计数与失效锚点链接，精简首页 `IMPORTANT` 速报并同步详情页 `12/15` 速报 | 首页导航锚点、各页计数口径与排版对齐一致 |
| **全仓 DS V4.1 Flash（`1017` / `1214` / `未知`）迁移透明度补齐** | `2026-12-15 14:55`（全仓表格统一落标） | ① 实采确认 **FreeMilk** 官网已切 **`1214`**（6 处 `1214`、`0` 处 `1017`，仍 ⚠️ 避坑），**腾讯云原厂直供**（`deepseek/deepseek-flash`）与 **魔搭 API-Inference** 已同步 **`1214`**；② 将 `1017` / `1214` / `未知(待核)` 及部署精度标签直接合并入 [coding-plans.md](./docs/coding-plans.md)、[ide-and-domestic.md](./docs/ide-and-domestic.md)、[models-matrix.md](./docs/models-matrix.md) 与 [README.md](./README.md) 各对应条目 | 全仓 15 项海外 + 13 项国内 DS V4.1 Flash 路由迁移状态一目了然 |
| **补充收录 FreeMilk（`55 / 2.8★` · ⚠️ 避坑专区）** | `2026-12-15 14:43`（[freemilk.ai/terms](https://www.freemilk.ai/terms) · [privacy-policy](https://www.freemilk.ai/privacy-policy)） | 新增收录 `Milq Inc.` 旗下免费移动端编码 Agent **FreeMilk**（`$0` 广告赞助、`00:00 UTC` 日刷，含 Opus 5.5 / DS V4.1 Flash），同时标注四项高危风险：无 ZDR、Coding Sessions 默认对外商业授权训练（可构成数据出售 Sale）、Opt-out 不溯及既往、内嵌 `trygravity.ai` 广告像素；海外主榜同步更新为 `29+2` 家 | 已同步更新 [README.md](./README.md)、[coding-plans.md](./docs/coding-plans.md#36-freemilkfreemilkai-避坑无-zdr--默认商业授权训练--可构成数据出售--广告追踪55--28)、[ide-and-domestic.md](./docs/ide-and-domestic.md)、[deals-and-risks.md](./docs/deals-and-risks.md) 与 [coding-plan-scores.svg](./assets/coding-plan-scores.svg) |
| **DS V4.1 Flash（`1017` vs `1214`）12/15 浏览器复核** | `2026-12-15 12:52`（真实浏览器 DOM 复核） | 真实浏览器核查发现静态抓取漏掉的 2 家 `1214`：① **Synthetic**（`synthetic.new/pricing/models` 已上线 `DeepSeek-V4.1-Flash-1214 (Beta)`）；② **Kilo Pass**（`kilo.ai/leaderboard` 已上线 `DeepSeek V4.1 Flash 1214 (new)`）；③ 确认 **CodingPass**（`zh/models` 展示 `1017` / ID `deepseek-v4.1-flash`）、**Atlas Cloud**（`zh/coding-plan` 无日期后缀）与 **dl.new**（ID 仍 `-1017`）暂未见 `1214` | 已同步更新 [README.md](./README.md) 与 [models-matrix.md](./docs/models-matrix.md) |
| **DS V4.1 Flash（`1017` vs `1214`）12/15 17 站全量实采** | `2026-12-15 11:45`（实图纠偏 + 17 站直采） | ① **新增确认 `1214`**：**OpenCode Go**（用户实图确认中文套餐页已明确标为 `DeepSeek V4.1 Flash 1214 新`·`43,300`/`$100`，此前匿名英文抓取命中了旧缓存）、**Zro·MoonMath**、**NanoGPT**、**七牛云**、**PPIO 派欧云**，连同 **OpenDesign / Ollama / OpenKodo / 阿里云百炼** 共 9 家已上 `1214`；② **静态页仍标 `1017`（部分后端待实测）**：CodingPass / Atlas / Kilo / Synthetic / dl.new / CommandCode / **天翼云 TokenHub**；③ 联通/讯飞/商汤仍未标快照 | 已同步更正 [README.md](./README.md) 与 [models-matrix.md](./docs/models-matrix.md) |
| **腾讯云 Token Plan（`12/15 12:00` 活动到期）** | `2026-12-15 12:00`（[个人积分活动](https://cloud.tencent.com/document/product/1823/140042)） | `12/04–12/15 12:00（北京）` 限时优惠（Hy4 5 折 / Kimi K3.1 Pro 6.5 折 / 托管 DS Flash 3 折）按期结束，恢复标准积分抵扣价 | 已同步更新 [README.md](./README.md)、[ide-and-domestic.md](./docs/ide-and-domestic.md) 与 [deals-and-risks.md](./docs/deals-and-risks.md) |
| **OpenKodo** | `12/15 09:00` 北京 [套餐公告](https://x.com/OpenKodo/status/2132642004568051967) · [档位公告](https://x.com/OpenKodo/status/2132486061305831505) | `1214` 已从仅钱包转入全套餐，Lite / Go / Pro 列 `$40 / $100 / $250`；Max / Ultra 拟停售，已有订户不受影响 | 公告未披露高档 `1214` 单模型上限；10:35 接口与实测见上。续订政策待核；[附录](./openkodo-models.md)保留 `12/14` 接口实测，另列公开目录 |
| **OpenCode Go / OpenDesign** | [Go 目录](https://models.opencode.ai/providers/opencode-go/) · [OpenDesign 额度规则](https://open-design.ai/model-credits/) | Go 标准 Flash 已指向 `1214`，单用 `$100/月`；OpenDesign 标准 `1214` 为 `0.5×`，纳入指定档年终限时不限量 | 不外推到 Fast 或 Eco。详见[版本矩阵](./docs/models-matrix.md#-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-15) |
| **Ollama / Kilo / NanoGPT / CodingPass** | [Ollama](https://ollama.com/library/deepseek-v4.1-flash) · [Kilo](https://kilo.ai/models/deepseek-deepseek-v4-1-flash-1214) · [NanoGPT](https://nano-gpt.com/models/text/deepseek/deepseek-v4.1-flash-1214) · [CodingPass](https://codingpass.ai/usage-limits) | Ollama 云端两版并列；Kilo 目录、NanoGPT API 列 `1214`，CodingPass 套餐表仍标 `1017` | 不把目录上架、按量价或测评视为套餐升级；[早鸟截止次日](https://codingpass.ai/pricing)新购 Go / Plus 调价，Pro 不变 |
| **腾讯云 / 百度千帆 / MiniMax** | [腾讯云](https://cloud.tencent.com/document/product/1823/130051) · [千帆](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) · [M Plan](https://platform.minimax.io/docs/m-plan/intro) | 腾讯云原厂直供已标 `1214`，托管 `1017` 另计；千帆列 `1214` 文本 API V2。海外 M Plan 四档 M4、DS Flash 只计周额度 | 千帆 Token Plan 待核；[分清 MiniMax 自家模型与 DS 闲时优惠](./docs/ide-and-domestic.md) |
| **ChatGPT / Codex** | [12/14 起分批](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) · [共享额度](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) | 已切换的 Plus / Business Standard 同时受 `5h` 与周窗口限制，Pro / Business Premium 仅周窗口 | 高推理聊天与 Codex 共用，Instant 文字不扣；未推断个人余量 |

---

## 2026-12-14 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **DeepSeek V4.1 Flash（`1017` vs `1214` 与自建/量化/未知）全仓专项核查** | `2026-12-14 21:45`（Gemini App 全网实证） | DeepSeek `12/14` 发布 `DeepSeek-V4.1-Flash-1214` 并切换官方 API。实查全仓路由：① **海外**：`OpenCode Go / CodingPass / Ollama (MXFP8自建) / OpenKodo / Kilo / Synthetic / NanoGPT / FreeBuff (Q8_0量化) / dl.new / Zro (FP8自建) / NIM` 截至今日均为 **`1017`**；`OpenDesign`（含 `Eco` 低优先级队列）为**官方原厂直连无量化**（版本未标）；② **国内**：`百炼 / 腾讯托管 / 火山 / 华为MaaS / PPIO / 七牛 / 千帆 / 魔搭API` 均为 **`1017`**；`MiniMax` 为 **`DeepInfer` 自建全精度**（版本未标）；`腾讯云原厂直供`、`天翼云`、`联通云`、`讯飞星辰`、`魔搭API切1214` 均标 `🔍 待核` | 已新增专项对照表至 [docs/models-matrix.md](./docs/models-matrix.md#-deepseek-v41-flash-版本快照1017-vs-1214与部署精度专项对照2026-12-14) 并同步 [README.md](./README.md) 与 [deals-and-risks.md](./docs/deals-and-risks.md) |
| **国内 6 家新品按真实 Token 倍率重评（`MiniMax M Plan 78` 领先新晋各家）** | `2026-12-14 18:12`（联网核实与规则重算） | 联网核实新增 6 家真实杠杆后下调虚高分：`天翼云 (73·积分折算待核)`、`摩尔线程 (70·约3× Claude Pro但仅GLM-4.7)`、`联通云 (69·¥15/6M折¥2.5/1M近按量1×)`、`讯飞星辰 (69·¥199起且倍率待核)`、`魔搭魔粒 (66·¥0纯免费无付费高倍)`、`商汤日日新 (62·仅公测¥0未开付费)`；海外 6 家维持严格 `1×=10–15` 重评（`Antigravity 71 / NIM 71 / Poe 68 / Puter 60 / Bolt 60 / v0 60`） | 已同步更新 [README.md](./README.md)、[ide-and-domestic.md](./docs/ide-and-domestic.md)、[deals-and-risks.md](./docs/deals-and-risks.md) 与 [domestic-coding-plan-scores.svg](./assets/domestic-coding-plan-scores.svg) |
| **OpenKodo（中立恢复评分 `42 / 2.1★` · ⚠️ 避坑观察）** | `2026-12-14 09:38`（`api/public/plans` + `12/14 09:32` 周一实测） | ① 鉴于目录趋稳于 `46` 款、新增 `Lite/Ultra` 档且开源 Flash 系（`DS` 周一 `0.98×`/周末 `0.49×`、`hy4-flash` `1.00×`、`glm-5.3-flash` `1.27×`）与 `muse-ember-1.1`（`0 micros`）稳定运行，中立恢复量化评分 **`42 / 100`（`2.1★`：`杠杆 20 + 透明 2 + 稳定 2 + 覆盖 8 + 生态 7 + 合规 3`）**；② 明确列示硬伤与风险：`12/14 09:32` 实测 `gpt-6.2-astra` 仍 **`10.00×`**、`gpt-6.3-astra` **`5.24×`**、`gpt-6.2-sol` **`5.88×`**（阴阳账单未修），`gpt-6-luna` 仍 `404`，老订户 `12/12` 砍额，主体未公开 | 恢复量化评分并重绘 [coding-plan-scores.svg](./assets/coding-plan-scores.svg)，列于 `DeepAI (50)` 之下、`Charm Hyper (33)` 之上，保留避坑警示 |
| **OpenDesign（`Year-End Sale` 大促）** | `2026-12-14 09:35`（[open-design.ai/pricing](https://open-design.ai/pricing/)） | 官网上线 `Year-End Sale up to 60% off`（含 Go `$8/mo`、Plus `$16/mo`、Pro `$80/mo`、Max `$160/mo`、Ultra `$600/mo`）；Pro/Max/Ultra 无限量模型窗延至 **`14d / 30d / 365d`**；全站 `All 57` 款 | 已同步 [docs/coding-plans.md](./docs/coding-plans.md) 与 [README.md](./README.md) |
| **GitHub Copilot（`12/14` 退役生效）** | `2026-12-14`（[退役公告](https://blog.github.com/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/)） | 今日正式下线 `Claude Fable 5`、`Claude Haiku 4.5`（个人年付保留）、`Gemini 3.8 Flash`、`Gemini 4 Argon`、`Grok 4.6`、`Kimi K3`（仍标 `To be announced` 无官方替补） | 已更新 [deals-and-risks.md](./docs/deals-and-risks.md) |
| **OpenCode Go / FreeBuff / OpenKodo** | `2026-12-14 09:28–09:35`（[opencode.ai/console/go](https://opencode.ai/console/go) · [freebuff.com](https://freebuff.com/blog/freebuff-launch) · [api/public/plans](https://api.openkodo.dev/api/public/plans)） | ① **OpenCode Go** 官网套餐表确认回升至 `31` 款；② **FreeBuff** `2026-12` 默认免费切为 `DeepSeek V4.1 Flash`（1M）并扩展至桌面/Web/移动端（仍 ⚠️ 避坑）；③ **OpenKodo** `api/public/plans` 正式写入 `Ultra ($500)` 档及逐模型上限（`46` 款标价未变） | 已同步更新各对应文档与 [openkodo-models.md](./openkodo-models.md) |
| **OpenDesign · 年终活动补核** | `2026-12-14`（[Go FAQ](https://go.open-design.ai/#faq)） | Ultra 首月 `$300/450/600`，原月价 `$500/750/1,000`，首年预付 `$2,400/3,600/4,800`；指定 10 款月付不限量 `14/30/30` 天，年付 `90/180/365` 天 | 上述早间记录为最高档示例；补齐 [Coding 周限与旗舰池](./docs/coding-plans.md)，Ultra 次年金额待核 |
| **CodingPass / DevPass** | `2026-12-14`（[退款条款](https://codingpass.ai/refund-policy) · [DevPass](https://devpass.llmgateway.io/pricing)） | CodingPass 常规全退须付款后 14 天内且首月用量 ≤5%，年付不按全年算；新增 DevPass 三档月池、日限、旗舰周限和超额扣费条件 | [榜外观察](./docs/coding-plans.md)，不改评分 |
| **OpenKodo / OpenCode** | `2026-12-14`（[官方回复](https://x.com/OpenKodo/status/2132175400457617774) · [Go 表](https://opencode.ai/console/go) · [Console](https://opencode.ai/docs/console/models/#free-models)） | Ember 1.1 在 OpenKodo 限单并发；Hy4 Flash 总 RPM 不是个人配额。OpenCode 英文表本轮 `30` 行，保留早间 `31` 款快照，单列 Console 限免 Hy4 Flash | [模型矩阵](./docs/models-matrix.md)区分付费与免费路由，不推断停服 |
| **IDE / 国内订阅** | `2026-12-14`（[Antigravity](https://antigravity.google/docs/plans/) · [Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models) · [方舟](https://console.volcengine.com/ark/region%3Acn-beijing/docs/coding-plan-personal-model-discount)） | 补 Free / Plus 周限和 Pro 试用差异、方舟长期活动及腾讯跨期计费；Copilot 退役日以公告为准，支持表仍列部分型号 | [订阅速查](./docs/ide-and-domestic.md)不将公告日期视为全量切换实测 |

---

## 2026-12-13 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **MiniMax M Plan 国内重评（`75 → 78 / B+`）** | `2026-12-13 22:10`（[README.md](./README.md) · [ide-and-domestic.md](./docs/ide-and-domestic.md)） | 结合 `12/13` 新增自部署 `DeepSeek Flash`（100% 对齐官方峰谷价+叠加倍率）、全模态（M4+H3）及 `Explore/Build` 核心不计 `5h` / `Scale` 无 `5h` 限流优势，MiniMax 续费杠杆 `17→19`、模型代际 `17→18`，总分 **`75 → 78`（B+ 级，国内第 8 / 并列 Kimi）** | 已同步更新 [README.md](./README.md)、[ide-and-domestic.md](./docs/ide-and-domestic.md) 与 [domestic-coding-plan-scores.svg](./assets/domestic-coding-plan-scores.svg) |
| **OpenKodo · Ultra / Astra / Ember** | `2026-12-13 22:07` 北京（[套餐](https://openkodo.ai/pricing) · [计费](https://openkodo.ai/docs/billing) · [官方回复](https://x.com/OpenKodo/status/2132038351289201058)） | 新增 Ultra `$500/月`，单模型最高 `$6,250`；Flash 1017 / Hunyuan 4 Flash、Flash Eco、GLM-5.3 上限分别为 Max 的 `5× / 2× / 3.5×`。Astra 锁价扩至 Ultra，Ember 积分制仍在设计 | [套餐表](./docs/coding-plans.md)与[附录](./openkodo-models.md)区分官网与接口实测；不叠加各模型额度，不改评分 |
| **Grok Build / Zed / Work 与 Codex / Qoder** | `2026-12-13 22:07` 北京（[Grok](https://docs.grok.com/build/agents-window/models/gpt-6-3-astra) · [Zed](https://zed.dev/pricing) · [Business](https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits) · [Qoder](https://docs.qoder.com/events/minimax-m4-discount)） | 核实 Grok Build 第三方模型扣费与长上下文整单计费、Zed 试用上限与托管留存例外；区分 Astra 随席增量与付费点数、Qoder 活动期与期后费率；补记个人版付费重置和 Copilot CLI 限额 | 同步[IDE 订阅](./docs/ide-and-domestic.md)及[活动与风险](./docs/deals-and-risks.md)；保留历史实测 |
| **12/13 晚间增量巡检（MiniMax / Atlas / dl.new / CommandCode）** | `2026-12-13 21:40`（[经济观察报](http://www.eeo.com.cn/2026/1213/1124483.shtml) · [atlascloud.ai](https://atlascloud.ai/coding-plan) · [dl.new](https://dl.new/pricing) · [commandcode.ai](https://commandcode.ai/docs/provider)） | ① **MiniMax M Plan** `16:12` 官宣正式接入自部署 **`DeepSeek Flash`**（100% 对齐官方刊例与峰谷分时价并叠加 M Plan 倍率）；② **Atlas Cloud** 横幅切为 `Alibaba HappyWan` 首促 9 折（`$0.045/s` 起，原 `Seed Audio 1.5` 70% off 下线）；③ **`dl.new`** 解除待核，确认 Free 为免绑卡 `10M/周`（首次触顶赠 `50M`），Launch 首月 5 折已于 `12/12 PT` 结束并上线 Ultra Fast 三档；④ **CommandCode** 移除已到期的 `subq-savant-1.4:free` 并核实 `GO` 档调用 API 须额外 credits、`GOAT+` 直接可用；⑤ **OpenKodo** `api/public/plans` 维持 `46` 款（`08:33Z` 刷新部分模型时间戳） | 已同步更新 [README.md](./README.md)、[ide-and-domestic.md](./docs/ide-and-domestic.md) 与 [deals-and-risks.md](./docs/deals-and-risks.md) |
| **OpenKodo（维持 `46` 款 · 🚫 不推荐）** | `2026-12-13` 实时拉取 [api/public/plans](https://api.openkodo.dev/api/public/plans) | ① **`subq-savant-1.4`** 已从公开接口移除（`19` 聊天 + `3` 图像 `wallet_only` + `24` 视频 `wallet_only`）；② `12/12 13:17 UTC` 新增 **`gpt-6.3-astra`**（标价 `$8.00 / $40.00 / $0.40`），Go `$10 / 70次`、Pro `$25 / 180次`、Max `$125 / 910次`（Lite 不可用） | `allowances_enforced: true` 及历史暗倍率/阴阳账单问题未撤回，维持 🚫 不推荐购买，[openkodo-models.md](./openkodo-models.md) 已同步 |
| **OpenKodo（目录与活动）** | `12/13` [目录](https://openkodo.ai/models) · [套餐](https://openkodo.ai/pricing) · [公告](https://x.com/OpenKodo/status/2131745336968561129) | 公开目录 `39 → 38`，与上行接口 `46` 分列。Astra 半价 `$4 / $20` 至 `12/15`，符合条件的 Max 当期每月最多折合原价 `$250`；Ember 标免费至 `12/16` | 套餐页写 GPT 旗舰 Pro 起，与接口 Go 额度冲突，未实测；不改历史倍率 |
| **OpenCode Go** | `12/13` [英文套餐表](https://opencode.ai/console/go) | `31 → 30`，不再列限时 Flash Fast；标准 `1017` 不变。Beam / Iceman / SubQ 均标限时 | 不判定端点停服；`∞` 不豁免每日请求上限 |
| **CommandCode** | `12/13` [套餐](https://commandcode.ai/docs/resources/pricing-limits) · [Max](https://commandcode.ai/docs/plans/max) · [API](https://commandcode.ai/docs/provider) | GPT-6.3 Astra 从 Max 起，10× / 20× 月上限 `$100 / $200`；合并重复 Max 行，更新限免与日限 | GO 月池不付 API；SubQ 活动已截止，Ember 至 `12/15` |
| **榜外观察** | `12/13` [dl.new](https://dl.new/pricing) · [Zro](https://zro.moonmath.ai/docs/plans) | 补充 dl.new 缓存折算周池、Zro 新旧订户月池及两家免费档边界 | 免绑卡试用与周限口径不同；不改榜单、权重和评分 |
| **Qoder International** | `2026-12-13 00:00 (UTC+8)`（[M4 活动规则](https://docs.qoder.com/events/minimax-m4-discount)） | MiniMax M4 每日免费池（`0×`）按期于 `12/12 24:00` 结束，未见延期公告 | `0.16×` 为活动期内每日免费池用尽后的倍率，期后费率待核 |
| **GitHub Copilot** | `2026-12-11` / `12-12`（[GPT-6.3 Astra](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) · [Decision Models](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) · [退役公告](https://blog.github.com/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/)） | ① **GPT-6.3 Astra** 面向 Pro+/Max/Business/Enterprise 开放，**按原厂标价 usage-based 计费**（不走常规高级请求倍率）；② **Decision Models** 面向全档位开放公测（CLI `--decision` / SDK）；③ **`12/14`（明日）** 将下线 6 款模型（`Fable 5`、`Haiku 4.5`[个人年付例外]、`Gemini 3.8 Flash`、`Gemini 4 Argon`、`Grok 4.6`、`Kimi K3`） | 需注意 Astra 独立按量账单，非包内无限/固定倍率 |
| **Grok Build（原 Cursor）/ NanoGPT / CommandCode / OpenCode Go** | `2026-12-12`（[Grok Build](https://docs.grok.com/build/agents-window/models/gpt-6-3-astra) · [NanoGPT](https://nano-gpt.com/models/text/openai/gpt-6.3-astra) · [CommandCode](https://commandcode.ai/changelog) · [LiteLLM](https://models.litellm.ai/providers/opencode_go)） | ① **Grok Build** 上线 `GPT-6.3 Astra` 替代 `6.2 Astra` 成默认 Astra（第三方模型，扣预付点数或 `Other Models` 池；>272K `2×` 入/`1.5×` 出、Fast `2×`）；② **NanoGPT** 新增按量 `openai/gpt-6.3-astra`（`$8/$40/$0.40`，不入 Pro `$12` 开源池）；③ **CommandCode** 发布 CLI `v0.5.0`（Studio/Usage 改进，套餐价无变动）；④ **OpenCode Go** 经 LiteLLM 收录 `Longcat 2.5` 与 `Subq Savant 1.4 Free`（12/13 官网套餐表已核对，见上） | Grok Build / NanoGPT 均不把 6.3 Astra 计入基础订阅池 |
| **国内 9 家 & 配套生态** | `2026-12-12` – `12-13`（[百炼权益](https://www.aliyun.com/benefit/client/index) · [QClaw 公告](https://www.shobserver.com/wx/detail.do?id=1183570) · [MiniMax 动态](https://finance.eastmoney.com/a/202612113953327283.html)） | ① 国内 9 家主力套餐价无涨价或缩水；② **腾讯 QClaw** 将于 `12/24 00:00` 停服，支持退款及迁移至个人版 WorkBuddy 领 `1,000` 积分补贴；③ **MiniMax** `12/11` 公开版 M4 限制部分前沿能力并内测 **MIM 内部模型**；④ **百炼**「Token Plan + Qoder CN」组合新购减 `¥5` | `12/15 12:00` 腾讯云个人折抵与 `12/18 20:00` Kimi 旧别名下线临近 |
| **海外 22 家权重校准（杠杆 35 + 生态含新模型试用 12）** | `2026-12-13`（[README.md](./README.md) · [coding-plans.md](./docs/coding-plans.md)） | 为严格拉开 `6×–20×` 真杠杆 Coding Plan 与 `0.5×–1×` IDE 附带额度的量级差距，海外 6 维权重校准为 **杠杆(35)+透明(18)+稳定(13)+覆盖(12)+生态与新模型试用(12)+主体合规(10)**（新模型限免/常驻免费池纳入第 5 维加分）：**OpenCode Go (`89` S 级)** 领跑、**OpenDesign (`82`)**、**Atlas (`80`) = CodingPass (`80`)**、**Qoder Intl (`79`)**、**CommandCode (`72` 高杠杆但条款警示)**；`Zed Pro (73)`、`Augment (72)` 等 `0.5×–1×` 订阅回归真实杠杆定位（国内 13 家独立体系保持不变） | 已同步重绘 [coding-plan-scores.svg](./assets/coding-plan-scores.svg) 与海外决策树 |
| **全量数据准确性审计与 `🔍 待核` 标记（38 家）** | `2026-12-13`（Gemini App 全网逐项核查） | ① **海外修正**：`TRAE Intl` §2.3 旧价 `$10→$20`；`Warp` 补全 Provider ZDR + SOC 2 及各档美金定价；`Mistral Vibe` 补全 Team `$24.99/人·月`；`Factory` 明确 ZDR 仅限 Business+；`Zed Personal` 改为无 AI/无限 BYOK+14 天 Pro 试用；`Augment` 补录 LLM 推理 **40% 固定服务费**及 Harness 旗下主体；`OpenDesign` 补全首年续费原价、`Go Ultra ($400/$600)` 及 `15` 款 Coding 模型；`Atlas Cloud` 官网已逐模型列明 Cache 读写倍率；`NanoGPT` `2×` 模型增至 `18` 款；`Charm Hyper` Free 档已下线且 Shred 档用于训练；`Grok Build` 补录第三方监测 `$8/$30/$100/$200`；② **国内修正**：`PPIO` 补全 `¥1,598/¥4,798/¥13,998` 及加量包；`七牛云` 补全 `S/M/B` 与个人 `¥79/¥99起`；`百度千帆` 明确首月促销价 vs 原价 `¥9.9/¥40/¥200/¥600`；③ **无法核实项**：已在 [deals-and-risks.md §4](./docs/deals-and-risks.md#4-订阅制待核清单) 统一标出 `🔍 待核` | 已同步修正全仓 5 个文档，确保无过时或未标注的存疑字段 |

---

## 2026-12-12 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **ChatGPT Work / Codex** | `2026-12-12` 北京（[发布](https://openai.com/index/introducing-gpt-6-3-astra/) · [Business 额度](https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits)） | GPT-6.3 Astra 分批开放；Business 同套餐 Standard 速度下随席用量约为 6.2 Astra 的 3 倍，购买点数后两款每 token 扣点相同；ChatGPT 登录的 Codex CLI 至少 `0.177.1` | 不等于 3 倍工作区点数或账户已开通，不混同直接 API |
| **OpenCode Go** | `2026-12-12`（[赠送条款](https://opencode.ai/docs/console/go/#gift-go) · [v2.4.6](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)） | 基础 Go 新增一次性赠送方案（`1 / 3 / 6 / 12` 个月）；TUI / Desktop `/usage` 可查已连接套餐的 5h、周、月窗口 | 赠送不是自动续费或 Go Plus / Teams 权益，账号资格待结账确认 |
| **OpenKodo** | `2026-12-12`（[CLI](https://openkodo.ai/docs/cli#usage) · [用量 API](https://openkodo.ai/docs/api#subscription-usage-for-quota-plugins)） | 上线终端配额查询；CLI 与 API 对 5h/7d 重置口径不一致 | 不更改 `12/11` 模型实测、评级或账单记录；实际重置待核 |
| **OpenCode Go / Teams** | `2026-12-12`（[套餐表](https://opencode.ai/console/go) · [计费](https://opencode.ai/docs/console/go/#billing-cycles)） | 目录 `30 → 31` 款；新增限时 Flash Fast，Go / Plus 月等效 `$20 / $80`；Teams 改为 1 席起 | 与标准版共用额度；Teams 按人独立计算 |
| **CodingPass / GitHub Copilot** | `2026-12-12`（[CodingPass](https://codingpass.ai/changelog) · [Copilot](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/)） | GPT-6.3 Astra：CodingPass 个人档 `15/22/27 → 15/22/28`，仅 Pro，团队套餐另支持；Copilot 开放给 Pro+、Max、Business、Enterprise | 不含 CodingPass Go / Plus 或 Copilot Pro；评分不变 |
| **火山方舟 / Kiro** | `2026-12-12`（[Coding Plan](https://docs.volcengine.com/docs/ark/coding-plan-personal-model-discount?lang=zh) · [Agent Plan](https://docs.volcengine.com/docs/ark/agent-plan-personal-model-discount?lang=zh) · [Kiro](https://kiro.dev/changelog/models/)） | 补录 GLM-5.4 延期与 M4 活动截止日；Kiro 企业版法兰克福配置可由管理员启用 Ergo 预览 | 区分可用量折算与抵扣系数；Ergo 请求可在欧盟外处理 |

---

## 2026-12-11 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（维持 `46` 款 · 🚫 不推荐）** | `2026-12-11 10:08`（[api/public/plans](https://api.openkodo.dev/api/public/plans) + 真实 Key 实测） | ① **`subq-savant-1.4`** 接口标价已于 `12/10 21:54` / `12/11 01:17` 从 `0/0/0` 改标 **`$0.10 / $0.50 / $0.01`**，但 `12/11 10:08` 实测 `123 tokens` 暂仍返回 `used=0`；② **`gpt-6-luna`** 从 `404` 恢复可用，实测 `4,392` 入（`4,224` 缓存）+ `9` 出，理论 `63.54 μ$` 实扣 **`315 μ$`（`4.96×` 暗倍率）**；③ **`muse-ember-1.1`** 实测仍 `0 micros` | 标价与实际扣费持续不一致，仍 🚫 不推荐购买，[openkodo-models.md](./openkodo-models.md) 已同步 |
| **Qoder International** | `2026-12-11`（[退役公告](https://docs.qoder.com/release-notes/model-retirement-notice)） | 今日 `12/11` 正式按公告停服 Service Accounts 旧档及 `Qwen3.7 / GLM-5.2 / MiniMax-M2.7, M3` 等旧模型 | 不自动切换，需手动改用可用替代模型 |
| **Synthetic / NanoGPT / Z.ai / CommandCode** | `2026-12-11`（各官网实时核对） | ① **Synthetic** 补全 `Big $90`、`Bigger $300` 两档；② **Z.ai / 智谱** 纠偏积分半价规则为**非高峰时段半价**（高峰为工作日 `14:00–18:00 UTC+8`）并补全海外 V3 `Lite $18 / Pro $80 / Max $168`；③ **CommandCode** 核实 `MOAT` 为 PAYG 折扣会员；④ **NanoGPT Pro** `$12/月`、`60M/周` 与 `17` 款 `2×` 核实无变动 | 已同步更新 `docs/coding-plans.md` 与 `docs/ide-and-domestic.md` |
| **CommandCode / Kimi Code / OpenKodo** | `2026-12-11`（[Provider API](https://commandcode.ai/docs/provider) · [Kimi Code 模型公告](https://www.kimi.com/code/docs/kimi-code/models.html) · [OpenKodo 账单](https://openkodo.ai/docs/billing#changes-in-december-2026)） | 补核 CommandCode 两条限免及 GO 的额外点数规则、Kimi 两个旧别名 12/18 20:00（北京）下线、OpenKodo 视频与图片规则的不同生效日 | 只修订公开条款，不改评级、原实测或实际扣费记录 |

---

## 2026-12-10 复核

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **Qoder 国际版** | [M4 活动规则](https://docs.qoder.com/events/minimax-m4-discount) | 符合条件账户有每日免费池，至北京 12/13 00:00 | 不与 12/11 Service Accounts 退役混同 |
| **OpenCode** | [Google 试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) · [Console 定价](https://opencode.ai/docs/console/models/#pricing) | 个人 Google AI Ultra 独立月额度试点至 2027/01/09；另有临时按量模型 `deepseek-v4.1-flash-ultra-fast`，每百万 tokens 输入 $1.20 / 缓存读取 $0.024 / 输出 $4.80 | 两者均不计为 Go 套餐新增权益；Ultra Fast 未公布结束时间 |
| **OpenKodo（`45 → 46` 款 · GPT 下放 Go + 阴阳账单复发）** | `2026-12-10 18:01`（真实 API Key + 控制台账单实测） | ① `gpt-6.2-astra`（Go `$10 / 70次`）与 `gpt-6.2-sol`（Go `$15 / 440次`）下放 Go；`gpt-6-luna` 回架目录但接口 `404`；`gpt-6.1-terra` 仍 `402`；② **阴阳账单复发**：`astra` 后台显示 `$0.003731`（`~1.06×`），实扣 `remaining-micros` 却达 **`37,310 μ$`（后台 `10.00×` / 标价 `10.57×`）**；`sol` 后台显示 `$0.001058`（`~1.07×`），实扣 **`6,223 μ$`（后台 `5.88×` / 标价 `6.32×`）**；且代理注入约 `5.2K` 缓存 | 继续 🚫 明确不推荐购买，[openkodo-models.md](./openkodo-models.md) 已同步 |
| **OpenKodo（`44 → 45` 款 · 维持 🚫 不推荐）** | `2026-12-10 09:54`（[api/public/plans](https://api.openkodo.dev/api/public/plans) + [模型目录](https://openkodo.ai/models) + [公告](https://x.com/OpenKodo/status/2130665239100485859)） | ① 接口新增 **`subq-savant-1.4`**（`4M/4M`，标价 `0/0/0`，`daily_request_limit: 1,000`，限免至 `12/13`，四档可用）；② **`muse-ember-1.1`** 于 `12/10 09:52` 再次 API Key 实测 `115 tokens` 仍返回 `x-openkodo-credits-used-micros: 0`；③ `glm-5.3` / `-flash` 于 `12/10 03:17` 刷新时间戳 | 与历史实扣及 `allowances_enforced: true` 砍额分列；评分维持清零不推荐 |

## 2026-12-09 复核

> 覆盖：CodingPass 目录扩容（`12/19/24 → 15/22/27` 款）· OpenKodo `43` 款实时增量（图像回架全 `wallet_only` + `vision` 标签 + Flash `offpeak` 恢复）· `12/09` 窗口推进；增补国内外价格、额度与限时权益交叉核对。

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（`43 → 44` 款 · `muse-ember-1.1` 隐藏限免实测）** | `2026-12-09 18:00`（[api/public/plans](https://api.openkodo.dev/api/public/plans) + 真实 Key 实测） | `12/09 15:29` 新上 Meta `Muse` 系列 **`muse-ember-1.1`**（`1M` 上下文 / `512K` 输出，`Lite/Go/Pro/Max` 可用、`wallet_only: false`）；官网与公开接口标价 **`$0.07 / $0.35 / $0.002`**，但**真实 API Key 实测 14 & 165 tokens 均返回 `x-openkodo-credits-used-micros: 0`（剩余 `87671017` 未扣减）** | 当前实际不扣套餐额度（隐藏限免），但因官网已标价且风控频改，随时可能恢复扣费；维持 🚫 不推荐购买 |
| **CodingPass（维持 `73 / 3.7★` B 级）** | `2026-12-09`（[官方日志](https://codingpass.ai/changelog) + [额度表](https://codingpass.ai/zh/usage-limits)） | Go/Plus/Pro `12/19/24 → 15/22/27` 款；新增 `GLM-5.4 / MiniMax-M4 / Qwen4 Max`，既有 `Qwen3.8 Flash` 调低子帽。四款的月 / 周 / 5h 上限分别为 Go `$24/$24/$4`、Plus `$75/$75/$12.50`、Pro `$180/$180/$30`；Gemini 4 Hydrogen 从 Plus 起、Neon 仅 Pro | 仍扣共享池，不额外赠送余额；既有账号切换时点未核；评分不变 |
| **OpenKodo（`40 → 43` 款 · 维持 🚫 不推荐）** | `2026-12-09 10:17`（[api/public/plans](https://api.openkodo.dev/api/public/plans)） | `12/07 23:44` 回架 `3` 款图像（`qwen-image-3.0` `$0.026987/张`、`wan2.7-image` `$0.029985/张`、`wan2.7-image-pro` `$0.074963/张`），**全部标 `wallet_only: true`**；`deepseek-v4.1-flash-1017` 与 `economy` 恢复 `offpeak` 半价字段（`$0.15/$0.003/$0.60`）；`12/09 00:03` `glm-5.3` / `-flash` / `-flashx` / `hy4-flash` 新增 `vision` 标签；`M4` 于 `09:50` 刷新时间戳 | `allowances_enforced: true` 及 Go 踢出 GPT+FlashX、Pro 暴砍 `67%–88%`、24 视频 `wallet_only` 均无松动，继续不推荐 |
| **国内 9 家独立 6 维体系 & IDE 加分同步（[ide-and-domestic.md](./docs/ide-and-domestic.md#2-国内-coding-plan-订阅独立-6-维评判体系--9-家主力)）** | `2026-12-09 10:43`（BigModel / 百炼 / 小米 MiMo / 腾讯 WorkBuddy / 阶跃 / Kimi / 火山 / MiniMax / 千帆） | ① **新增小米 MiMo Token Plan（`84` 分并列第 2）**：`¥39–¥659` 不设 5h 限流、首购/包年 88 折、0–8 点 `0.8×`、`ultraspeed` 限时开放给 Pro/Max（10× Pro）、耗尽暂停不扣费；② **IDE 配套纳入第 6 维加分**：腾讯因 `CodeBuddy + WorkBuddy` 工作台协同拿 `10/10`（总分 `77→79`）、阿里 `通义灵码/Qoder` 升至 `84`、火山 `Trae CN` 升至 `77`、百度 `Comate` 升至 `70`；重绘 [domestic-coding-plan-scores.svg](./assets/domestic-coding-plan-scores.svg) | 完整覆盖国内 9 家主力 + 三层模型额度限制 + IDE 生态联动加分 |
| **OpenDesign / Ollama / OpenCode Go 复核** | `2026-12-09`（[OpenCode](https://opencode.ai/console/go) · [OpenDesign 定价](https://open-design.ai/pricing/)） | OpenCode 公开 Go 套餐表为 `30` 款，与不同端点对象数分开；Step 5 Go/Plus 限时月等效 `$60/$180`，仍扣共享池。OpenDesign 新增 [Nano Banana 3 活动](https://banana3.live/)及 HappyWan API 档说明，旧 Motion Week 不作为当前常态价格；Ollama Pro `$20/$60` 不变 | 新活动与标准价格分开；主榜排名与分值不变 |
| **阿里云百炼 / 腾讯云** | `2026-12-09`（[百炼个人版](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [腾讯个人版](https://cloud.tencent.com/document/product/1823/130060/)） | 百炼四档 `¥39/79/139/312`，用量包 `¥100/20,000 Credits`；腾讯通用 / Hy 各档为订阅月积分，旧 Flash 迁移至原厂直供，和托管 3 折分开 | 不把固定积分误写成通用 Token 上限；WorkBuddy 会员积分另列 |
| **Qoder / MiMo / TRAE** | `2026-12-09`（[Qoder 公告](https://docs.qoder.com/release-notes/model-retirement-notice) · [MiMo 更新](https://mimo.mi.com/docs/zh-CN/updates/feature) · [TRAE CN](https://www.trae.cn/pricing)） | Qoder `12/11` 仅 Service Accounts 旧模型及 Performance 模型档，需手动切换；MiMo UltraSpeed 为 Pro/Max 限时；TRAE CN 免费档 `500` 积分/月，另有付费档 | 不外推到 Qoder 全订阅或 MiMo 永久权益 |

---

## 2026-12-08 复核

> 覆盖：OpenDesign `12/08` 口径冲突实查（`87 → 78`）· **全库 14 家（含 OpenCode / CommandCode / CodingPass）条款与黑历史深挖重算（方案 A）**

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenCode / CommandCode / CodingPass 黑历史补录重算** | `2026-12-08 02:04`（官方 `terms` / `privacy` / `security` / `usage-limits` / `go.md` 及社区事件） | ① **OpenCode Go（`88→85 / 4.3★` · A 级）**：补录 `2026-10-16` Console 旧系统遭入侵致约 `1.4%` 用户 API Key 泄露事件、`2026-01` Anthropic OAuth 封号下线、`DeepSeek Harness`/`Copilot`/`Kimi Code` 缺 `x-opencode-session` 缓存失效、误封 Go 仍续费、免费层 `HTTP 429/403` 动态限流及 DeepSeek ZDR 协议月续签；② **CommandCode（`72→63 / 3.2★` · 降至 C 级）**：实查 `commandcode.ai/terms`（`10-29` 版）明文写“最多仅保 `1:1`、Additional Credits 随时无通知撤销、未用不结转、`non-refundable`、多号永久封号、JAMS 仲裁、可向执法上报 Inputs/Outputs”，另含 `/internal/usage` 失真、`#392` 缓存暴扣与数周售后延迟；③ **CodingPass（`75→73 / 3.7★` · B 级）**：官网 Company 栏仍空白、`SOC 2: not yet`、不支持中国大陆 `fapiao`；非欧盟区默认启 `oaiq.min.js` 向 OpenAI 回传购买套餐/金额及邮箱 SHA-256 哈希；Go 开源模型单帽 `$40/月`（`$6.66/5h`）且并发计入 Subagent | **全场暂空 S 级**（OpenCode Go `85` 领跑 A 级）；**CommandCode 降入 C 级**；**CodingPass 微调至 `73`**；重绘 SVG 并同步双库 |
| **全库 14 家条款深挖与 6 维看板重算** | `2026-12-08 01:48`（各平台官网 `pricing` / `privacy-policy` / `terms` 实采） | ① **Chutes.ai**（原 `75`）：官网取消全部月付订阅，改行 *Pay per token* + GPU 按秒；② **FreeBuff**（`68→58 / 2.9★`）：隐私页明文 Prompt+击键/焦点用于广告、`GitHub` 人工审查、VPN 切 `AI Training` 且可授权/出售第三方、Didit 人脸锁；③ **DeepAI**（`64→56 / 2.8★`）：数据可授权第三方训练 AI 与定向广告/出售、`Code` 不含 API、超额扣费且 `Non-refundable`；④ **NanoGPT Pro**（`81→76 / 3.8★`）：`Cached input counts in full`、`17` 款模型按 `2×` 计费、指定节点自动切 PAYG；⑤ **Synthetic**（`83→80 / 4.0★`）：隐私页最长 `14 天`留存（非 strict ZDR）、`~202 分钟 +2%` 慢再生；⑥ **CommandCode**（维持 `72 / 3.6★` B 级）：补录 `+ processing fee`、GO 限 `Limited usage analytics`（24h 窗）；⑦ **Atlas/Kilo/CodingPass**：补全 BF 下线、周一零点双帽、5% 手续费、赠额月过期与无个人 PAYG 边界 | **FreeBuff / DeepAI** 移入/升格至 **`⚠️ 避坑`**；**Chutes.ai** 移出订阅评分榜留档；**Ollama Cloud（`82`）** 升至并列第二；同步重绘 `assets/coding-plan-scores.svg` 与全仓表格 |
| **OpenDesign（`87/4.4★ → 78/3.9★` · B 级）** | `2026-12-08 01:36`（[corouter 模型页](https://corouter.open-design.ai/zh/models/deepseek-v4-1-flash/) + [FAQ](https://open-design.ai/zh/help/faq/) + [Billing](https://open-design.ai/zh/help/billing/)） | **核实多项口径冲突与杠杆注水**：① 模型页写“闲时美元单价再降 50%（`$0.033/$0.132`）”，FAQ 却明写“**日常采用全天统一固定费率，不区分高峰与闲时**”；② `$220` 月额度仅针对 `Eco`，标准版 `DeepSeek V4.1 Flash` 每周上限仅 **`$30`（`5h $10`，全月 `$120`）**；③ 子域仍挂黑五假倒计时条幅，另有社区曝光仅留 4 位小数向上进一（`0.00015 → 0.0002`，待核） | 6 维度评分：`25→21`（杠杆）、`14→10`（透明度）、`13→12`（稳定性），总分 **`87 → 78 / 3.9★`（降至 B 级）**；同步重排 `README.md` 与 `coding-plan-scores.svg` |

---

## 2026-12-07 复核

> 覆盖：OpenKodo `12/07 01:13` 实时接口与实测核验（🚫 **明确不推荐购买**）· OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / DeepAI `12/07` 官网核查 · 同步 `ai_event` 12/07 到期窗口

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（🚫 明确不推荐购买）** | `2026-12-07 01:13`（API 实测 + [Plans 接口](https://api.openkodo.dev/api/public/plans)） | **硬限额全面回滚**：接口新增 `"allowances_enforced": true`；**Go 档（`$9.9`）踢出 `gpt-6.2-astra` / `sol` / `gpt-6.1-terra` / `glm-5.3-flashx`**（实测 `HTTP 402 wallet_required`），GPT 三款恢复 `7.2×` 原价标价（`$8/$40`、`$2/$10`、`$1/$5`）；**Pro 档（`$19.9`）主力模型上限暴砍 `67%–88%`**（`Opus/Sonnet 5.5` `$210→$25`、`M4` `$250→$30`、`FlashX` `$175→$25`、`Astra` `$75→$25`）；重新上架 `claude-haiku-5-5` 即实测 **`4.69×`**（`$0.47/$2.34`）、`MiniMax-M4` **`1.44×`**（`$1.15/$4.46`）且 Go/Pro 砍 `85%–88%`；`claude-fable-5-2` 仅限 `Max`（`$125`）；`Flash Eco` 涨至 `$0.30/$1.20`（谷时 `0.47×`）；**全部 `24` 款视频模型转为 `wallet_only: true`**；新增 `Lite $4.99`（`$40` 池/5 并发），`Max $99`（200 并发、`coming_soon: false`、首促 8 折至 `12/31`） | 推翻 `12/03` “无单模型上限”承诺，Go 档残废、Pro 旗舰大幅缩水且暗倍率反弹，**明确不推荐购买**（维持画中线暂不评分） |
| **OpenKodo（清空所有评分并移入避坑专区）** | `2026-12-07 18:56` | 清空红黑榜、`coding-plan-scores.svg` 中 OpenKodo 历史分（`89 / 4.5★`），将详表从 `§2.3` 完整移入 **`三、避坑 / 缩水 / 低性价比警示专区`（`§3.4`）**，并从 Mermaid 推荐选型决策树移除 | 彻底清理主推区与历史分，避坑警示与 SVG 看板完全一致 |
| **新增 Ollama Cloud Plans（`82 / 4.1★` · A 级，主榜扩至 `14` 家）** | `2026-12-07 18:34`（[ollama.com/pricing](https://ollama.com/pricing) 官网实采） | 收录 **Ollama Cloud Plans**：`Pay as you go $0`（3 并发、本地无限）、**`Pro $20/月`（`$200/年` · 含 `$60` 月度云端额度、`3×` 杠杆、`3` 并发）**、`Max $100/月`（含 `$300` 额度、`10` 并发）、`Team $500/月`（含 `$1,000` 共享额度、无限成员）及 `Enterprise`；支持 `GLM-5.4`、`DS 4.1 Flash / V4 Pro`（含 `Off-Peak` 半价）、`Kimi K3.1 Pro`、`Ergo` 等 `26` 款开源模型；美欧 NCP 托管 + **官方严格 ZDR（不记录不训练）** | 6 维度总分 `82 / 4.1★`（与 Atlas / Kilo 并列 A 级），并同步更新评分看板 SVG 与 10 秒决策树 |
| **5 大主流官网复核 & `12/07` 增量同步** | `2026-12-07`（OpenDesign / OpenCode Go / CodingPass / Atlas Cloud / DeepAI + `ai_event` PR #16） | `21:15` 二次复核 **OpenDesign / OpenCode Go / CodingPass / DeepAI** 价格与目录无变化；**Atlas Cloud** 原 `20% extra credits` 充值加赠文案已从官网撤下；同步 `ai_event` `12/07` 增量：**Qoder Service Accounts** `12/11` 下线旧档/模型、**GitHub Copilot** `12/14` 下线 6 款模型 | 推荐优先转向 **OpenCode Go / OpenDesign / CodingPass / Ollama Cloud** |

---

## 2026-12-06 复核

> 覆盖：OpenKodo `12/06 09:56` 实时接口与实测倍率核验 · OpenDesign / CodingPass / DeepAI / OpenCode Go / Atlas Cloud `12/06` 官网核查 · 同步 `ai_event` PR #12（腾讯云 12 月个人 Token Plan 活动）

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（`40 → 38` 款 & 实测）** | `2026-12-06 09:56`（API 实测 + [Plans 接口](https://api.openkodo.dev/api/public/plans) + [Pricing](https://openkodo.dev/pricing) / [Billing](https://openkodo.dev/docs/billing)） | **实时接口移除 `claude-haiku-5-5` 与 `gpt-6-luna`（实测 `HTTP 404 model_not_found`，总目录 `40 → 38` 款）**，但官网 Pricing（标 `soon`）与 Billing（称已包含）仍未删净；**`GPT-6.2 Astra / Sol` 实测降至 `2.80×–2.89×` / `2.67×–2.84×`**（`Astra $3.11–$3.21 / $15.56–$16.06`、`Sol $0.74–$0.79 / $3.71–$3.94`，约常规 4 折）；**`gpt-6.1-terra` 实测注入 `~5,225` 系统 token**（含缓存 `1.63×`，短请求反扣 `843` micros 高于 `Astra`）；`DS Eco`/`1017` 触发谷时 `0.46×`/`0.47×`、`GLM-5.3-Flash/FlashX` `1.31×/1.33×`、`hy4-flash` 峰时 `1.05×`、`MiniMax-M4` 两次 `HTTP 503 upstream_unavailable`；Pro 接口同步 **`20` API Key**，`Max` 仍 `coming_soon: true`（年付 `$990`），`model_allowances`（`$100/$80/$70/$30`）与 `M4` 文案（API `$100` vs 官网 `$15` vs 文档 `$10`）及欢迎额度（无 vs `$10`）存在多处冲突 | `Haiku/Luna` 下架且文档冲突；`Terra` 隐藏系统提示明显拉高短请求实费；`Eco` 谷时半价可用；维持画中线暂不评分 |
| **OpenDesign（Motion Week & 折扣）** | `2026-12-06` [Pricing](https://open-design.ai/pricing/) 实采 | 黑五正式结束后，当前转为 **`Motion Week`**（`DS Flash 1017` 全日谷价一周，Go/Plus/Pro/Max 每周等效 `$60/$80/$180/$300`，不叠共享额度，起止未标）；页面展示新月订首月 **8 折**、年付卡面 **7 折**（`$84/$168/$840/$1,680`），续费价仍待核 | 区分黑五结束与 `Motion Week`；共享额度与窗口不变 |
| **CodingPass（款数与涨幅纠偏）** | `2026-12-06` [Pricing](https://codingpass.ai/pricing) · [Models](https://codingpass.ai/models) | 官网确认 **Go/Plus/Pro 各 `12 / 19 / 24` 款**，价格及 `2 / 4 / 10` 并发不变；`12/25` 前持续订阅锁早鸟价，`12/26` 新用户 Go `$20`、Plus `$40`（Plus 涨幅 **`33.3%`**，修正此前 `+100%` 笔误） | 修正套餐款数与 Plus 涨幅；目录总数仍 `24` 款 |
| **OpenCode Go / Atlas Cloud** | `2026-12-06` [OpenCode](https://opencode.ai/console/go) · [Atlas](https://www.atlascloud.ai/coding-plan) | 官网仍列 **`31 / 17` 款**；OpenCode `$10/$40`、Atlas Starter/Lite `$10/$20`、`qwen3.8-max` `3.960/11.880` 保持 | 所核字段无新变动 |
| **DeepAI（年付折扣纠偏）** | `2026-12-06` [Pricing](https://deepai.com/pricing) | 标准年付实为**省 `25%`（75 折）**——Pro `$89.99/年`、Mega `$269.99/年`、Giga `$899.99/年`；黑五码已撤 | 修正旧 `8 折` 口径笔误，价格不变 |
| **OpenCode Go vs OpenKodo 看板 & 早期审计** | `2026-12-06` [anomalyco/opencode](https://github.com/anomalyco/opencode) · [assets/](./assets/) | 基于 `anomalyco/opencode` 上线首 10 天（`02-25~03-07`）真实 GitHub 提交与 OpenKodo `11/26–12/06` 追踪，新增 **`opencode-vs-openkodo.svg`**（首页折叠、详表 §2.3）与 **`openkodo-timeline-1126-1206.svg`**（`openkodo-models.md`、`deals-and-risks.md` §5）两张 SVG 看板 | 直观解释 S 级榜首 OpenCode Go 与暂不评分 OpenKodo 的稳定性及透明度本质差异 |
| **腾讯云个人 Token Plan & 下线** | `2026-12-06` 同步 [ai_event PR #12](https://github.com/jundestiny-bit/ai_event/pull/12) | 补录**个人 Token Plan 12 月活动**（`12/04 00:00–12/15 12:00` 北京：通用/Hy 版 Hy4 `5 折`、Hy4 Flash `8.8 折`；通用版托管 `DS V4.1 Flash 1017` `3 折`、`Kimi K3.1 Pro` `6.5 折`、`Step 5` `5.5 折`；原厂直供 `1017` 不参与）；同步 **TokenHub / CloudBase** 旧版 4 个 DS Flash ID `12/10 00:00` 下线 | 明确国内套餐积分折扣窗口与 `12/10` 迁移期限 |

---

## 2026-12-05 复核

> 覆盖：OpenKodo `12/05 09:48` 与 `17:08 / 17:46` 实测（`Flash Eco` 修复 `1.00×`、`MiniMax-M4` 涨价、`GPT-6.2` `3.25×`）· OpenDesign 黑五收官 · **`12/05` 全网增量复核（OpenKodo 38→40 · OpenCode 31 · CodingPass 27→24 · Atlas 调价）**

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo `09:48` 首次实测** | `2026-12-05 09:48`（API 实测 + `12/04` 接口 `38` 款） | **修复「阴阳账单」**（`Used` 响应头与 `Remaining` 实扣 `1.00×` 一致）；实测 **`GPT-6.2/6.1` `3.28×–3.33×`**（约 4.6 折）、**`Flash Eco` 曾高达 `2.38×`**（`$0.57/$2.29`）、`GLM-5.3-FlashX` `1.23×`、`MiniMax-M4` `~0.92×`；`DS 1017`（`0.48×`）与 `hy4-flash`（`0.55×`）触发谷时半价；Go 档 `HTTP 403` 锁死 Claude | 计费链路透明化；当时 `Flash Eco` 比 `1017` 贵 4 倍 |
| **OpenKodo（`38 → 40` 款 & `17:08/17:46` 复测）** | `2026-12-05 17:04Z–17:46`（接口 + API 实测 11 款） | **目录曾短暂扩至 `40` 款（`16 chat + 24 video`）**：新增 `claude-haiku-5-5` 与 `gpt-6-luna`（均实测 **`HTTP 503 provider_not_configured`**）；新增 `HappyHorse 1.1` ×3（`$0.067/s`，`1080P $0.090`）与 `MiniMax-H3` ×3（`$0.060–$0.075/s`），均为 **`wallet_only` 仅钱包计费**；**`Flash Eco` 修复为峰时 `1.00×` / 谷时 `0.46×`**（真实 `$0.24/$0.96`）；**`MiniMax-M4` 标价由 `$0.80/$3.10` 上调至 `$1.05/$4.05`**（峰时 `~1.00×`）；`gpt-6.2-astra` 实测 `3.25×`、`Sol` `3.16×`、`Terra` `2.84×`、`GLM-5.3-Flash/X` `1.31×/1.33×` | `Flash Eco` 高倍率坑填平；`M4` 变相涨价约 31%；修复先前误记视频 `$0.18/$0.72` 错误 |
| **OpenDesign（黑五收官 & 旗舰扩充）** | `2026-12-05` [Pricing](https://open-design.ai/pricing/) 实采 | `blackFridayEnd` 清空为 `""`（黑五正式结束）；编码新增 **`MiniMax M4`** 与 **`Hunyuan 4 Flash`**（`$60/$80/$180/$300`）；旗舰池 **`18 → 22` 款**（新增 `GPT-6.2 Astra/Sol`、`Gemini 4 Carbon`、`Hunyuan 4 Flash`） | 旗舰覆盖更全；移除黑五倒计时 |
| **OpenCode Go（实采 `31` 款）** | `2026-12-05` [OpenCode Go](https://opencode.ai/console/go) 实采 | 目录现 **`31` 款**：新增 **`GLM-5.4`**（Go `$15/$60`、5h `198/792`）与 **`MiniMax M4`**（`790/3,160`）；**`Kimi K3.1 Pro` 月额度由 `$15/$60` 修正为 `$60/$120`**（5h `588/1,180`） | 主力 GLM 补齐 5.4；K3.1 Pro 额度口径修正 |
| **CodingPass（`27 → 24` 款）** | `2026-12-05` [CodingPass Models](https://codingpass.ai/models) 实采 | 下架 `Gemini 3.8 Flash` / `Gemini 4 Argon` / `Gemini 4 Carbon` 三款；**`DS V4.1 Flash 1017` Plus 月额度翻倍为 `$125`（5h `7,060 → 17,700`）** | Gemini 线收缩；DS 1017 Plus 5h 请求翻倍 |
| **Atlas Cloud（`qwen3.8-max` 调价）** | `2026-12-05` [Atlas Cloud](https://www.atlascloud.ai/coding-plan) 实采 | **`qwen/qwen3.8-max` 由 `1.19/5.94` 调为 `3.96/11.88`**（cache 写 `4.95`/读 `0.5`，省 `40%` 不变）；`Doubao Seed 2.1 Turbo` 补录 `1.19/5.94` | Qwen 主力档倍率上调 |
| **DeepAI 黑五下线 & 黑箱预警** | `2026-12-05` 官网核查 | DeepAI `BLACKFRIDAY` 下线；`docs/coding-plans.md` 避坑区新增 **Wilco（`$59/$199`）** 与 **OpusClaude（`$68–$211`）** Claude/GPT 转售代理黑箱预警（不进 13 家评分） | 黑箱转售代理预警补齐 |

---

## 2026-12-04 复核

> 覆盖：OpenKodo 接口 `12/04 00:12Z` 调回 `39` 款（新增 `MiniMax-M4` / 下架 `Fable 5.2`）· OpenCode Go 回升 `32` 款 · DeepAI 黑五到期结转

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **全景背景核查补充 & OpenDesign 实体确认** | `2026-12-04 12:00` | 核实并补充 **OpenDesign** 主体为 `Powerformer, Inc.`（上海团队，创始人黄巍 Tom Huang，金沙江/高瓴投资，同系 Refly.ai），6 维得分由 `84` 升至 **`87 / 4.4★`**；补充 **OpenKodo** V2EX `@yunna11` 认领及火山引擎/AWS 渠道；在 `docs/coding-plans.md` 新增第六节 **9 家扩展生态 API 网关与算力背景核查总表**（Cindy、OpenGateway、Infron AI、OpenScale、Token Harbor、DeepRelay、MartLLM、Numes AI、Fortytwo）与风控 3 条启示 | 实体背书与风控边界进一步明晰 |
| **OpenKodo（32 → 39 款）** | `2026-12-04T00:12:47Z`（`api.openkodo.dev/api/public/plans`） | 新增 **`MiniMax-M4`**（聊天，`$0.80/$3.10`）、`dreamina-seedance-2-5-260628` 与 `MiniMax-H3`（3 款）/ `happyhorse-1.1`（3 款）视频模型；**下架 `claude-fable-5-2`**（Claude 仅剩 `Opus 5.5` / `Sonnet 5.5` 且仍限 `pro`/`max`） | 高频变动延续，维持**画中线暂不参与评分**与官网核实警示 |
| **OpenCode Go（29 → 32 款）** | `2026-12-04` 官网实采（`opencode.ai/console/go`） | 官网目录回升至 **32 款** | 仍为透明开源主力之一 |
| **DeepAI** | `2026-12-04 07:59`（北京） | `BLACKFRIDAY` 30% off 窗口（`2026-12-03T23:59:00Z`）已到期 | 移出活跃优惠窗口 |

---

## 2026-12-03 复核

> 覆盖：OpenKodo 接口 `12/03 00:13Z` 大幅调价与 Claude 回归 · OpenCode Go `12/03` 目录 `31 → 29` · 同步 `ai_event` PR #8（AWS Kiro / OpenDesign Go 5h/7d 窗口）

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo 高频变动预警 & 暂不参与评分** | `2026-12-03 23:11` | 在 `README.md`、`docs/coding-plans.md`、`openkodo-models.md` 醒目标注 **OpenKodo 近期调整频繁，数据可能不准，请在官网核实最新数据**；同时在 `README.md` 红黑榜、Mermaid 决策树及 `assets/coding-plan-scores.svg` 五维图中对 OpenKodo **画上中线（`~~89 / 4.5★~~`），标注「暂不参与评分」** | 避免高频变动导致评分失真，提醒订阅前以官网实时页面为准 |
| **排版重构 & 五维图看板接入** | `2026-12-03 15:05`（同步 `ai_event` `03:05Z` 复核） | `README.md`、`docs/coding-plans.md` 与 `docs/deals-and-risks.md` 全面升级为「核心速报精简 + `<details>` 技术细节折叠 + 看板承接」排版；引入 `assets/coding-plan-scores.svg` 五维评分象限图；折叠补录 `ai_event` 于 `12/03 02:44Z/03:05Z` 测得的 OpenKodo API 32 款（14 chat + 18 video）vs 官网 36 行差异 | 首页与正文信息密度大幅优化，多轮接口差异留档可追溯 |
| **OpenKodo 暗倍率揭露 & 评分重审** | `2026-12-03`（源码 `index-DucM56XJ.js` + `api/public/plans`） | **揭露隐藏 `credit_multiplier` 暗倍率**：MiniMax `1.0×`、Claude `1.2×`、DeepSeek/GLM-5.2 `1.4×`、GLM-5.3/混元 `1.5×`、`deepseek-v4.1-flash-economy` 高达 **`3.2×`**（有效 `$0.768/$3.072`，反超 `1017`）、GPT-6.2/6.1 为 **`4.3×`**（基准已按 `1/7.2` 换算）；同步在 `openkodo-models.md`、`coding-plans.md` 与 `models-matrix.md` 标明有效单价。结合并发（`20–40` vs `2–4`）、5h 窗口（`$50` vs `$33.33`）与钱包兜底，**OpenKodo 升至 `89 / 4.5★`**、**CodingPass 下调至 `83 / 4.2★`**，红黑榜与 Mermaid 决策树同步重排 | 避免按宣传「1:1」误判成本，并体现 OpenKodo Pro 对 CodingPass Plus 的综合反超 |
| **OpenKodo（37 → 36 款 + 取消单模型上限）** | `2026-12-03T00:13:21Z`（接口 + `openkodo.dev/pricing`） | **正式取消单模型上限**（`with no per-model ceiling`，所有模型共享总池）并新增 **Max `$99/月`（1,250 credits）**；**Claude Fable 5.2（`$8/$40`）、Opus 5.5（`$4/$20`）、Sonnet 5.5（`$2/$10`）与 `deepseek-v4.1-flash-economy`（`$0.24/$0.96`）回归**；GPT 8→3 款且大幅降价（`gpt-6.2-astra` `$1.11/$5.56`、`gpt-6.2-sol` `$0.28/$1.39`、`gpt-6.1-terra` `$0.14/$0.69`）；`hy4` 降为 `$0.8333/$2.50`、`hy4-flash` 降为 `$0.0694/$0.2778` | 旗舰 Claude/GPT 不再被 `$10/$17` 卡死 |
| **OpenCode Go（31 → 29 款）** | `2026-12-03` 官网实采（`opencode.ai/console/go`） | 在售列表移除 `GLM-5.2` 与 `Kimi K2.7 Code`；`Gemini 4 Argon` 限额由 `$30/$120` 下调为 **`$15/$60`**（5h `142`/`566`）；`Beam` 改为 `Contributor New` | **仍有单模型上限**；仍保留 `GLM-5.3` `$200/$400` 主力与 `Kimi K3 / K3.1 Pro` |
| **OpenDesign Go & AWS Kiro** | `2026-12-02` `ai_event` PR #8 同步 | OpenDesign Go 明确受 **5 小时与 7 天**双窗口限制（Flash 1017 最高 `$10/5h`、`$30/7d`；Flash Eco `$18/5h`、`$55/7d`）；**AWS Kiro** 补录永久免费 `50 credits/月` 及首升 Pro 赠 `500 trial credits` | 短时高并发需留意 OpenDesign Go 5h 上限；AWS Kiro 成为 Amazon Q IDE 停新注册后明确承接方案 |

---

## 2026-12-02 复核

> 覆盖：OpenKodo 接口 `2026-12-01T17:09:29Z` 目录精简实测 · 编程工具口径纠偏（PR #1~#3）· `12/02` 官网实时核验

| 平台 / 模块 | 时间戳 / 来源 | 本轮真实变化 | 影响 |
| :--- | :--- | :--- | :--- |
| **OpenKodo（68 → 37 款，-31）** | `2026-12-01T17:09:29Z`（`api.openkodo.dev/api/public/plans`） | **在售总数 68 → 37**：聊天 `29 → 19`（下架全部 5 款 Qwen、全部 3 款 Kimi、`deepseek-v4.1-flash-economy`、`MiniMax-M3.1-Flash`）；图像 `4 → 0`、嵌入 `2 → 0`（全部下架）；视频 `33 → 18`（下架 Seedance 4 款、HappyHorse 7 款、MiniMax-H3 4 款）。`glm-5.3-flashx`（`16:06:10Z`）涨价至 **`0.3944 / 1.3803`**（cache 读 `0.1124`）；单模型月上限由 8 档缩为 6 档（取消 `$33 / $22` 档）；[官方新手指南](https://openkodo.dev/docs/getting-started)明确新账号不再赠送体验额度 | 不再适合 Qwen / Kimi / 图像 / 嵌入需求；无免费体验金；Go 20 / Pro 40 并发不变 |
| **Grok Build（原 Cursor）** | `2026-11-30` 官宣（PR #3 同步） | 品牌统一为 **Grok Build**；**12/07 起** GitHub/Slack/Linear/Jira 等集成提及由 `@Cursor` 改用 `@Build`，CLI/API `agent` 保持可用 | 自动化流水线与 Bot 触发规则需在 12/07 前完成切换 |
| **Amazon Q Developer** | `2026-12-01` PR #3 同步 | 解除「停售传闻」待核：非整体停售，而是**分功能生命周期**——IDE 插件 `2026-05-15` 停新注册、`2027-04-30` 停支持；GitHub App `2026-11-18` 停新安装、`2027-01-30` 停支持 | 新团队勿再将 Amazon Q IDE 插件列为首选，编程助手首选调为 **Cline / Kiro** |
| **OpenCode Go** | `2026-12-01` PR #3 + `12/02` 官网实测 | OpenCode Console 免费模型**仅限 OpenCode 客户端**（外部调用返回 `403`）；`opencode.ai/console/go` 仍未渲染 Gemini 4 Argon 50% off | 免费兜底不可当作通用 API 中转 |
| **DeepAI / OpenDesign** | `2026-12-02` 官网实时核验 | `deepai.com/pricing` 仍保留 `BLACKFRIDAY`（`data-ends=2026-12-03T23:59:00Z`，北京 `12/04 07:59` 截止）；`open-design.ai/pricing` 仍保留 HTML 常量 `blackFridayEnd=2026-12-05T00:00:00+08:00` | 明日为 DeepAI 最后窗口；OpenDesign 可见文案仍待核 |
| **评分体系与决策树升级** | `2026-12-02`（自研 5 维度评分） | 建立 5 维度 100 分制评分体系（杠杆性价比 30% / 透明度 20% / 稳定性 20% / 模型覆盖 15% / 生态隐私 15%），完成全部 13 家订阅服务商定级（S/A/B/白嫖/避坑）；同步更新 10 秒决策树，纳入 Synthetic/Chutes/NanoGPT/Kilo Pass 并修正 OpenKodo 37 款与 OpenCode 客户端限制口径 | 评分与选型链路完整覆盖全库 13 家订阅方案 |
| **全网增补 4 家新兴订阅** | `2026-12-02` 全网检索 + 官网核验 | 新增 **Synthetic**（Go `$9` / Standard `$30` 官网实采）、**Kilo Pass**（`$19/$49/$199`，续订最高赠 40–50%，收 5% 手续费）、**NanoGPT Pro**（`$12/月` 含 60M/周开源池）、**Chutes.ai**（Plus `$10` / Pro `$20` TEE 隐私推理） | 补齐海外隐私 / 无速限 / 周大流量开源订阅拼图 |
| **与主库 ai_event 双向对齐** | `2026-12-02`（[ai_event](https://github.com/jundestiny-bit/ai_event) 回写） | 主库已同步接入本库 5 维度 100 分制评分体系、13 家订阅与 10 秒决策树；本库同步回写 **AWS Kiro**（50 credits 免费 + Pro `$20`–Power `$200` + 首升 Pro 赠当月剩余免费与 500 trial credits）、**TypingMind**（BYOK 买断 50% off / `BLACKFRIDAY2026` 6 折约 `$79`）、**OpenDesign Go** 5h/7d 用量窗口（PR #7）及 OpenKodo `2026-12-01T23:15:44Z` 时间戳 | 两库数据、评分体系与选型结论保持 100% 一致 |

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

</details>
