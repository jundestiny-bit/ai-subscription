#!/usr/bin/env python3
"""Single-source-of-truth SVG generator and markdown consistency auditor."""

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def load_scores(data_path: Path) -> dict:
    """加载并校验唯一评分源 data/scores.json。

    入参:
        data_path (Path): scores.json 的文件路径。
    返回值:
        dict: 校验通过的完整评分字典（包含 meta、overseas、domestic）。
    """
    data = json.loads(data_path.read_text(encoding="utf-8"))
    for track_key in ("overseas", "domestic"):
        track = data[track_key]
        dims_meta = track["dimensions"]
        if len(dims_meta) != 6 or sum(d["max"] for d in dims_meta) != 100:
            raise ValueError(f"{track_key}: 6 维满分之和必须为 100")
        for idx, item in enumerate(track["items"], 1):
            dims = item["dims"]
            if len(dims) != 6:
                raise ValueError(f"{track_key} #{idx} {item['name']}: dims 长度不为 6")
            for v, meta in zip(dims, dims_meta):
                if not (0 <= v <= meta["max"]):
                    raise ValueError(
                        f"{track_key} {item['name']}: 维度 {meta['label']} 分值 {v} 超出 [0, {meta['max']}]"
                    )
    return data


def render_svg(track_cfg: dict, output_path: Path) -> int:
    """根据单轨道评分配置按总分稳定降序渲染 SVG 看板并校验 XML 合法性。

    入参:
        track_cfg (dict): 单轨道配置（title/subtitle/footer/bar_x/row_step/dimensions/items）。
        output_path (Path): 输出 SVG 文件路径。
    返回值:
        int: 渲染写入的厂商条目总数。
    """
    items = sorted(
        enumerate(track_cfg["items"]),
        key=lambda pair: (-sum(pair[1]["dims"]), pair[0]),
    )
    row_step = track_cfg["row_step"]
    bar_x = track_cfg["bar_x"]
    note_dx = track_cfg["note_dx"]
    dims_meta = track_cfg["dimensions"]
    n = len(items)

    first_text_y = 124
    last_text_y = first_text_y + (n - 1) * row_step
    grid_y2 = last_text_y + 11
    grid_label_y = grid_y2 + 16
    footer_y = grid_label_y + 36
    canvas_h = footer_y + 20

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 {canvas_h}" width="100%" '
        f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, \'PingFang SC\', \'Microsoft YaHei\', sans-serif">',
        '  <defs><linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#0f172a"/><stop offset="100%" stop-color="#1e293b"/>'
        "</linearGradient></defs>",
        f'  <rect width="1280" height="{canvas_h}" rx="14" fill="url(#bgGrad)"/>',
        f'  <rect x="1" y="1" width="1278" height="{canvas_h - 2}" rx="13" fill="none" stroke="#334155" stroke-width="1.5"/>',
        f'  <text x="28" y="36" fill="#f8fafc" font-size="19" font-weight="700">{html.escape(track_cfg["title"])}</text>',
        f'  <text x="28" y="57" fill="#94a3b8" font-size="12">{html.escape(track_cfg["subtitle"])}</text>',
        '  <g transform="translate(28, 72)" font-size="11.5" fill="#cbd5e1">',
    ]
    for dm in dims_meta:
        lx = dm["legend_x"]
        lines.append(
            f'    <rect x="{lx}" y="0" width="11" height="11" rx="2" fill="{dm["color"]}"/>'
            f'<text x="{lx + 16}" y="10">{html.escape(dm["label"])}</text>'
        )
    lines.append("  </g>")
    lines.append("")

    for gx, gval in zip(track_cfg["grid_xs"], (50, 60, 70, 80, 90, 100)):
        lines.append(
            f'  <line x1="{gx}" y1="100" x2="{gx}" y2="{grid_y2}" stroke="#334155" stroke-width="1" stroke-dasharray="3,3"/>'
        )
        lines.append(
            f'  <text x="{gx}" y="{grid_label_y}" fill="#64748b" font-size="11" text-anchor="middle">{gval}</text>'
        )

    for rank, (_, item) in enumerate(items, 1):
        text_y = first_text_y + (rank - 1) * row_step
        rect_y = text_y - 12
        archived = item.get("archived", False)
        title_fill = "#cbd5e1" if archived else "#e2e8f0"
        if archived:
            lines.append('  <g opacity="0.55">')
        lines.append(
            f'  <text x="28" y="{text_y}" fill="{title_fill}" font-size="12.5" font-weight="600">'
            f'{rank:02d}. {html.escape(item["name"])}</text>'
        )
        x = bar_x
        for val, dm in zip(item["dims"], dims_meta):
            w = val * 6
            lines.append(f'  <rect x="{x}" y="{rect_y}" width="{w}" height="15" fill="{dm["color"]}" rx="2"/>')
            x += w
        total = sum(item["dims"])
        lines.append(
            f'  <text x="{x + 10}" y="{text_y}" fill="{item["score_color"]}" font-size="13" font-weight="700">{total}</text>'
        )
        lines.append(
            f'  <text x="{x + note_dx}" y="{text_y}" fill="#94a3b8" font-size="11.5">{html.escape(item["note"])}</text>'
        )
        if archived:
            lines.append("  </g>")

    lines.append(
        f'  <text x="28" y="{footer_y}" fill="#64748b" font-size="11">{html.escape(track_cfg["footer"])}</text>'
    )
    lines.append("</svg>")

    svg_content = "\n".join(lines) + "\n"
    output_path.write_text(svg_content, encoding="utf-8")
    ET.parse(output_path)
    return n


def sync_readme_tables(scores_data: dict, readme_path: Path, domestic_doc_path: Path = None) -> tuple:
    """根据唯一评分源 data/scores.json 自动生成并替换 README.md 双轨主榜与国内 6 维详表。

    入参:
        scores_data (dict): 由 load_scores 加载的完整评分字典。
        readme_path (Path): README.md 文件路径。
        domestic_doc_path (Path | None): 可选，docs/ide-and-domestic.md 路径；传入时同步生成国内 6 维详表。
    返回值:
        tuple: (海外 README 行数, 国内 README 行数, 国内详表行数)。
    """
    text = readme_path.read_text(encoding="utf-8")

    # 1. 构建海外主榜表格（在售按总分降序 + 停售归档置于末尾）
    ov_active = sorted(
        [(idx, it) for idx, it in enumerate(scores_data["overseas"]["items"]) if not it.get("archived")],
        key=lambda p: (-sum(p[1]["dims"]), p[0]),
    )
    ov_archived = [it for it in scores_data["overseas"]["items"] if it.get("archived")]

    ov_lines = [
        "| 梯队 | 平台 | 6 维评分 | 主体 / 阵营 | 推荐档位 & 价格 | 核心亮点 / 实测扣分项 |",
        "| :---: | :--- | :---: | :--- | :--- | :--- |",
    ]
    for _, it in ov_active:
        rm = it["readme"]
        total = sum(it["dims"])
        stars = ((total + 1) // 2) / 10.0
        score_cell = re.sub(r"\*\*\d+\s*/\s*[\d.]+★\*\*", f"**{total} / {stars:.1f}★**", rm["score_cell"])
        ov_lines.append(
            f"| {rm['tier']} | {rm['platform']} | {score_cell} | {rm['entity']} | {rm['price']} | {rm['summary']} |"
        )
    for it in ov_archived:
        rm = it["readme"]
        ov_lines.append(
            f"| {rm['tier']} | {rm['platform']} | {rm['score_cell']} | {rm['entity']} | {rm['price']} | {rm['summary']} |"
        )
    for rm in scores_data["overseas"].get("extra_archived_rows", []):
        ov_lines.append(
            f"| {rm['tier']} | {rm['platform']} | {rm['score_cell']} | {rm['entity']} | {rm['price']} | {rm['summary']} |"
        )

    # 2. 构建国内主榜表格（按总分降序）
    dm_sorted = sorted(
        enumerate(scores_data["domestic"]["items"]),
        key=lambda p: (-sum(p[1]["dims"]), p[0]),
    )
    dm_lines = [
        "| 排名 | 平台 | 等级 / 总分 | 主力定价 | 旗舰 / 主力 / 实惠分层与核心机制 | 生态 / IDE 配套 |",
        "| :---: | :--- | :---: | :--- | :--- | :--- |",
    ]
    for rank, (_, it) in enumerate(dm_sorted, 1):
        rm = it["readme"]
        total = sum(it["dims"])
        dm_lines.append(
            f"| **{rank}** | {rm['platform']} | **{rm['grade']} / {total}** | {rm['price']} | {rm['summary']} | {rm['ide']} |"
        )

    ov_block = "<!-- BEGIN:OVERSEAS_TABLE -->\n" + "\n".join(ov_lines) + "\n<!-- END:OVERSEAS_TABLE -->"
    dm_block = "<!-- BEGIN:DOMESTIC_TABLE -->\n" + "\n".join(dm_lines) + "\n<!-- END:DOMESTIC_TABLE -->"

    new_text, n1 = re.subn(
        r"<!-- BEGIN:OVERSEAS_TABLE -->.*?<!-- END:OVERSEAS_TABLE -->",
        lambda _: ov_block,
        text,
        flags=re.S,
    )
    new_text, n2 = re.subn(
        r"<!-- BEGIN:DOMESTIC_TABLE -->.*?<!-- END:DOMESTIC_TABLE -->",
        lambda _: dm_block,
        new_text,
        flags=re.S,
    )
    if n1 != 1 or n2 != 1:
        raise RuntimeError(f"README.md 表格标记缺失或重复 (overseas={n1}, domestic={n2})")

    readme_path.write_text(new_text, encoding="utf-8")

    dm_detail_count = 0
    if domestic_doc_path is not None and domestic_doc_path.exists():
        dd_lines = [
            "| 排名 | 平台 | 等级 | 总分 | 续费杠杆 `/25` | 模型代际 `/20` | 限流/缓存透明 `/20` | 工具兼容 `/15` | 条款合规 `/10` | 生态/IDE `/10` | 套餐价格与核心规则摘要 |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
        ]
        for rank, (_, it) in enumerate(dm_sorted, 1):
            rm = it["readme"]
            dd = it["domestic_detail"]
            d1, d2, d3, d4, d5, d6 = it["dims"]
            total = sum(it["dims"])
            dd_lines.append(
                f"| **{rank}** | {dd['platform']} | **{rm['grade']}** | **{total}** | {d1} | {d2} | {d3} | {d4} | {d5} | {d6} | {dd['summary']} |"
            )
        dd_block = "<!-- BEGIN:DOMESTIC_DETAIL_TABLE -->\n" + "\n".join(dd_lines) + "\n<!-- END:DOMESTIC_DETAIL_TABLE -->"
        d_text = domestic_doc_path.read_text(encoding="utf-8")
        new_dtext, n3 = re.subn(
            r"<!-- BEGIN:DOMESTIC_DETAIL_TABLE -->.*?<!-- END:DOMESTIC_DETAIL_TABLE -->",
            lambda _: dd_block,
            d_text,
            flags=re.S,
        )
        if n3 != 1:
            raise RuntimeError(f"docs/ide-and-domestic.md 详表标记缺失或重复 (matches={n3})")
        domestic_doc_path.write_text(new_dtext, encoding="utf-8")
        dm_detail_count = len(dd_lines) - 2

    return len(ov_lines) - 2, len(dm_lines) - 2, dm_detail_count


def audit_docs(scores_data: dict, repo_root: Path) -> list:
    """体检仓库 Markdown 文档与唯一评分源的分数及家数一致性。

    入参:
        scores_data (dict): 由 load_scores 加载的评分源字典。
        repo_root (Path): 仓库根目录路径。
    返回值:
        list: 发现的不一致告警列表；为空列表表示全部通过。
    """
    issues = []
    meta = scores_data["meta"]
    readme_text = (repo_root / "README.md").read_text(encoding="utf-8")

    expected_badge = f"海外{meta['overseas_active']}%2B{meta['overseas_archived']}"
    if expected_badge not in readme_text:
        issues.append(f"README.md 顶部徽章未匹配 {expected_badge}")

    # 校验 README 主榜表格中每一家厂商的分数是否与 scores.json 一致
    for track_key in ("overseas", "domestic"):
        for item in scores_data[track_key]["items"]:
            if item.get("archived"):
                continue
            total = sum(item["dims"])
            short = item.get("readme_key") or item["name"].split("（")[0].split("(")[0].strip()
            pattern = re.compile(rf"\[[^\]]*{re.escape(short)}[^\]]*\]\([^)]+\)\s*\|\s*[^|]*\b{total}\b")
            if not pattern.search(readme_text):
                # 兼容国内表「等级 / 总分」或海外表「总分 / 星级」两种格式
                alt_pat = re.compile(rf"{re.escape(short)}[^\n]{{0,120}}\b{total}\b")
                if not alt_pat.search(readme_text):
                    issues.append(f"README.md 未找到 {track_key} 厂商 `{short}` 的当前分 `{total}`")

    # 检查跨文件海外家数是否与 meta 一致（防止旧家数残留）
    ov_a, ov_b = meta["overseas_active"], meta["overseas_archived"]
    ov_total = ov_a + ov_b
    for rel in ("README.md", "docs/ide-and-domestic.md", "docs/ttft-latency.md"):
        doc_path = repo_root / rel
        if not doc_path.exists():
            continue
        doc_text = doc_path.read_text(encoding="utf-8")
        for m in re.finditer(r"海外\s*(?:Coding Plan（)?(\d+)(?:\+|%2B)(\d+)", doc_text):
            if (int(m.group(1)), int(m.group(2))) != (ov_a, ov_b):
                issues.append(f"{rel} 存在过期海外家数 `{m.group(0)}`（应为 `{ov_a}+{ov_b}`）")
        if rel == "docs/ttft-latency.md":
            for m in re.finditer(r"海外\s*(\d+)\s*家", doc_text):
                if int(m.group(1)) != ov_total:
                    issues.append(f"{rel} 存在过期海外总家数 `{m.group(0)}`（应为 `海外 {ov_total} 家`）")

    # 检查 .DS_Store 是否残留
    if (repo_root / ".DS_Store").exists():
        issues.append("根目录存在多余的 .DS_Store 文件")

    return issues


def main() -> int:
    """命令行入口：支持按需渲染 SVG、执行文档体检或两者全跑。

    入参:
        无（通过 sys.argv 解析 --render / --audit 参数）。
    返回值:
        int: 进程退出码（0 表示全部通过，1 表示存在体检告警）。
    """
    parser = argparse.ArgumentParser(description="同步 ai-subscription 双轨 SVG 看板、README 表格并体检一致性")
    parser.add_argument("--render", action="store_true", help="仅重新生成两张 SVG")
    parser.add_argument("--sync-readme", action="store_true", help="仅重新生成 README.md 双轨主榜表格")
    parser.add_argument("--audit", action="store_true", help="仅执行全仓一致性体检")
    args = parser.parse_args()

    any_flag = args.render or args.sync_readme or args.audit
    run_render = args.render or not any_flag
    run_readme = args.sync_readme or not any_flag
    run_audit = args.audit or not any_flag

    repo_root = Path(__file__).resolve().parent.parent
    scores_data = load_scores(repo_root / "data" / "scores.json")

    if run_render:
        n_ov = render_svg(scores_data["overseas"], repo_root / "assets" / "coding-plan-scores.svg")
        n_dm = render_svg(scores_data["domestic"], repo_root / "assets" / "domestic-coding-plan-scores.svg")
        print(f"[OK] Rendered SVGs: overseas={n_ov} rows, domestic={n_dm} rows (XML validated)")

    if run_readme:
        r_ov, r_dm, r_dd = sync_readme_tables(
            scores_data,
            repo_root / "README.md",
            repo_root / "docs" / "ide-and-domestic.md",
        )
        print(f"[OK] Synced tables: README overseas={r_ov}, README domestic={r_dm}, domestic detail={r_dd}")

    if run_audit:
        issues = audit_docs(scores_data, repo_root)
        if issues:
            print(f"[WARN] Found {len(issues)} audit issue(s):")
            for msg in issues:
                print("  -", msg)
            return 1
        print("[OK] Audit passed: 0 drift issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
