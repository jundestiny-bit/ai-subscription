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
    parser = argparse.ArgumentParser(description="同步 ai-subscription 双轨 SVG 看板并体检文档一致性")
    parser.add_argument("--render", action="store_true", help="仅重新生成两张 SVG")
    parser.add_argument("--audit", action="store_true", help="仅执行全仓一致性体检")
    args = parser.parse_args()

    run_render = args.render or not args.audit
    run_audit = args.audit or not args.render

    repo_root = Path(__file__).resolve().parent.parent
    scores_data = load_scores(repo_root / "data" / "scores.json")

    if run_render:
        n_ov = render_svg(scores_data["overseas"], repo_root / "assets" / "coding-plan-scores.svg")
        n_dm = render_svg(scores_data["domestic"], repo_root / "assets" / "domestic-coding-plan-scores.svg")
        print(f"[OK] Rendered SVGs: overseas={n_ov} rows, domestic={n_dm} rows (XML validated)")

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
