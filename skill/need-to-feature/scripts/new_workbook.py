#!/usr/bin/env python3
"""Combine selected empty templates into one new Markdown workbook, without overwriting."""
import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ALL = tuple(range(1, 9))


def labels(values, default):
    if values is None:
        return default
    result = [v.strip() for v in values]
    if (not result or len(result) != len(set(result)) or
            any(not v or len(v.splitlines()) > 1 or any(ch in v for ch in "|<>") for v in result)):
        raise ValueError("请使用不重复的单行名称，不含竖线或尖括号。")
    return result


def resize_matrix(source, touchpoints, layers):
    block = re.search(r"^\| 支撑面 \|.*(?:\n\|.*)+", source, re.M)
    if not block:
        raise ValueError("找不到第 02 步的矩阵。")
    original = block.group().splitlines()
    cols = labels(touchpoints, [c.strip() for c in original[0].split('|')[2:-1]])
    rows = labels(layers, [r.split('|')[1].strip() for r in original[2:]])
    grid = ["| 支撑面 | " + " | ".join(cols) + " |", "|" + "---|" * (1 + len(cols))]
    grid.extend("| " + r + " |" + "  |" * len(cols) for r in rows)
    return source[:block.start()] + "\n".join(grid) + source[block.end():]


def build(title, stages=ALL, touchpoints=None, layers=None):
    title = title.strip()
    if not title or len(title.splitlines()) != 1:
        raise ValueError("请使用一行非空标题。")
    if not stages or any(i not in ALL for i in stages):
        raise ValueError("阶段请填 1 到 8 的数字。")
    custom = touchpoints is not None or layers is not None
    if custom and 2 not in stages:
        raise ValueError("自定义矩阵需要选入第 02 步。")
    sections = ["# " + title, "按需填写〔提示〕，删除无关项。没有证据的内容请保留为待确认或未验证。"]
    for stage in dict.fromkeys(stages):
        files = list(ASSETS.glob(f"{stage:02d}-*.md"))
        if len(files) != 1:
            raise ValueError(f"第 {stage} 阶段模板缺失或重复，请检查技能包。")
        source = files[0].read_text(encoding="utf-8").strip()
        if stage == 2 and custom:
            source = resize_matrix(source, touchpoints, layers)
        if not source.startswith(f"# {stage:02d}"):
            raise ValueError(f"第 {stage} 阶段标题和文件名不一致。")
        in_fence = False
        lines = []
        for line in source.splitlines():
            if line.startswith("```"):
                in_fence = not in_fence
            if not in_fence and line.startswith("#"):
                line = "#" + line
            lines.append(line)
        sections.append("\n".join(lines))
    return "\n\n".join(sections) + "\n"


def save(path, title, stages, touchpoints=None, layers=None):
    if path.suffix.lower() != ".md":
        raise ValueError("请选择 .md 格式的新文件。")
    if ASSETS.resolve() in path.resolve().parents:
        raise ValueError("请将工作簿保存到项目目录，保留模板目录的原始内容。")
    content = build(title, stages, touchpoints, layers)
    with path.open("x", encoding="utf-8") as handle:
        handle.write(content)


def main():
    parser = argparse.ArgumentParser(description="创建可填写的 Markdown 需求工作簿。已有文件不会被覆盖。")
    parser.add_argument("output", type=Path, help="目标 .md 文件，父目录须已存在")
    parser.add_argument("--title", default="从需求到产品功能实现", help="工作簿标题")
    parser.add_argument("--touchpoints", nargs="+", help="按用户经历排列的触点列名")
    parser.add_argument("--layers", nargs="+", help="纵向支撑面行名")
    parser.add_argument("--stages", type=int, choices=ALL, nargs="+", default=ALL,
                        help="按输入顺序选阶段，如 --stages 2 3 7，默认全选")
    args = parser.parse_args()
    try:
        save(args.output, args.title, args.stages, args.touchpoints, args.layers)
    except FileExistsError:
        parser.error("目标已存在，请换用新文件名。")
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"已生成 {args.output}")


if __name__ == "__main__":
    main()
