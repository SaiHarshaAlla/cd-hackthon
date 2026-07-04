from __future__ import annotations

import html


def tree_svg(tree: dict | None) -> str:
    if not tree:
        return _empty_svg("No parse tree was generated.")

    nodes = _layout(tree)
    by_id = {node["id"]: node for node in nodes}
    paths: list[str] = []
    shapes: list[str] = []

    for node in nodes:
        for child in node["children"]:
            target = by_id.get(child["id"])
            if not target:
                continue
            paths.append(
                f'<path d="M {node["x"]} {node["y"] + 22} C {node["x"]} {node["y"] + 70}, '
                f'{target["x"]} {target["y"] - 70}, {target["x"]} {target["y"] - 22}" />'
            )
    for node in nodes:
        label = html.escape(str(node["label"]))
        shapes.append(
            f'<g transform="translate({node["x"]},{node["y"]})">'
            '<rect x="-34" y="-20" width="68" height="40" rx="8" />'
            f'<text text-anchor="middle" dominant-baseline="middle">{label}</text></g>'
        )

    return _svg_shell("\n".join(paths + shapes))


def _layout(root: dict) -> list[dict]:
    levels: list[list[dict]] = []

    def visit(node: dict, depth: int) -> None:
        while len(levels) <= depth:
            levels.append([])
        levels[depth].append(node)
        for child in node.get("children", []):
            visit(child, depth + 1)

    visit(root, 0)
    positioned: list[dict] = []
    for depth, level in enumerate(levels):
        for index, node in enumerate(level):
            positioned.append(
                {
                    **node,
                    "x": ((index + 1) * 1100) / (len(level) + 1),
                    "y": 48 + depth * 86,
                }
            )
    return positioned


def _empty_svg(message: str) -> str:
    return _svg_shell(f'<text x="550" y="260" text-anchor="middle">{html.escape(message)}</text>')


def _svg_shell(body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 520" role="img">
<style>
path {{ fill: none; stroke: #94a3b8; stroke-width: 2; }}
rect {{ fill: #ccfbf1; stroke: #0f766e; stroke-width: 1.5; }}
text {{ font: 700 14px Inter, Arial, sans-serif; fill: #134e4a; }}
</style>
{body}
</svg>
"""
