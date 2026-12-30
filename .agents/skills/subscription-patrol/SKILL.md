---
name: subscription-patrol
description: 执行 ai-subscription 仓库的增量巡检、实时核验、严格 v1.1 6 维评分与 4 层验收推送流程。当用户要求巡检、更新仓库、查询未收录订阅、核实价格变化或补充/重评某家订阅时激活。
---

# ai-subscription 增量巡检 SOP

## 1. 基线与并发采集
- 先跑 `git log --oneline -3 && git status --short` 确认最新 commit 与工作区干净；以 `data/scores.json` 的 `meta` 为当前家数唯一真相（不要硬编码）。
- 并行发起：
  1. **`gemini-app` MCP `dispatch`**（模型 `Helium`，严格只读）：brief 必须写明最新 commit、当前家数、**已排除基线清单**（防止重复上报旧发现）、待查重点与输出 `result.md` + 末行 `DONE`。若遇 `exit 13`（无空闲槽），不要弹窗抢焦点，直接改用 `search_web` + `ego-browser`。
  2. **实时 API 核验**：
     - `OpenKodo`: `curl -sS --max-time 10 https://openkodo.ai/api/public/status`（递归提取 `ttft_sec`、`tok_per_sec` 与最新 `incidents`）。
     - `OpenCode Go`: `curl -sS --max-time 10 https://opencode.ai/inference/go/v1/models`（检查条目总数及 `featured` / `monthly_usage` / `zdr`）。

## 2. 冲突与新站实测辟谣（必走 `ego-browser`）
- 凡涉及 **新收录候选** 或 **搜索摘要与基线冲突**（典型如 `CodingPass` 反复缓存旧价、`EastRouter` `/privacy 404`、`CoralBricks` 订阅卡 vs PAYG、`RouterPlus` 暂停新购），必须用 `ego-browser`（先读 `ego-browser` SKILL，`waitUntil: "domcontentloaded"`，结束后 `task.finish({ keep: [] })`）实查官网。
- 重点核实 5 项：**法人注册实体名**、**隐私/ZDR/训练/广告追踪**、**包月内模型 vs PAYG 模型边界**、**并发/窗口/缓存计费**、**条款与退款**。

## 3. 双轨 `v1.1` 严格 6 维评分红线（满分 100，完整锚点以 `README.md` 双轨 `<details>` 为唯一真相）
> 打分或重评前先读 `README.md` 对应轨道的 `<details>` 分档细则，不在 Skill 内复制全文以免双份漂移。
- **海外轨道**（`杠杆 35 + 透明 18 + 稳定 13 + 覆盖 12 + 生态 10/限免≤2 + 合规 10`）：
  - **杠杆**：按官方刊例计有效杠杆，**不拿厂商自家超低 PAYG 倒扣**；无限额度但限 `1–2` 并发**封顶 `26`**。
  - **透明**：竞品表严重失实、`/privacy 404`、未披露缓存计费或无 ETA 限购须明确扣分。
  - **合规**：无 ZDR / 未披露法人实体 ≤ `5`；强制广告追踪或商业授权训练/售卖数据重扣至 `0–3`。
- **国内轨道**（`续费杠杆 25 + 模型代际 20 + 限流/缓存透明 20 + 工具兼容 15 + 条款合规 10 + 生态/IDE 10`）：
  - **续费杠杆**：剔除首月 `¥9.9/¥19.9` 诱饵，一律按常驻续费/年付单价折算（`~1×` 打 `8–12`）。
  - **限流/缓存透明**：**不支持缓存命中 / 缓存 `1:1` 全额扣额 / `>64K` `4×` 跳档**强制扣 `4–6` 分。
  - **工具兼容**：仅限 `1` 个 API Key 或禁非交互脚本扣 `2–4` 分。
- **变动前先问**：新增/调分/改文案推送前（除非用户本轮已明确指示直接提交），用 `ask_question` 给按钮确认范围。

## 4. SSOT 更新与 4 层验收
1. **自动生成层**：改 `data/scores.json`（禁止手改 `README.md` 与 `docs/ide-and-domestic.md` 的 `<!-- BEGIN/END:... -->` 表格块）；同步调整 `meta.last_reviewed` / `overseas_active` / 看板 `title` & `subtitle` & `domestic.footer`。
2. **Markdown 正文层**：
   - `README.md`：`> [!IMPORTANT]` 严格保持 **4 条短句**（长日期清单下沉 `docs/deals-and-risks.md`）；同步顶部徽章、双轨表头与决策树。
   - 新增/重评同步 `docs/coding-plans.md`、`docs/ttft-latency.md`、`docs/ide-and-domestic.md`（若家数变化）。
3. **脚本校验 + SVG 层**：运行 `python3 scripts/sync_scores.py`（必须 **`0 drift issues`** 且自动校验两张看板 SVG 与旧家数残留）；若改过其他 SVG，补跑 `ET.parse` 校验全部 `assets/*.svg`。
4. **日志层**：在 `changelog.md` 顶部记录当期 `## YYYY-MM-DD 复核`（标注时间戳、来源 URL、真实变化与影响）。

## 5. 提交与推送规范
- **commit message 一律用单引号**（防止 zsh 展开 `$5` / `$74` 等美元符号）。
- 推送前若遇远端新 PR，先 `git pull --rebase origin main`，保留双方内容后重跑 `python3 scripts/sync_scores.py` 再推。
- 结束前按全局规则用 `ask_question` 提供按钮确认是否还有其他调整。
