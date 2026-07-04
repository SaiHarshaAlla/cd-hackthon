import { useMemo } from "react";
import { TreeNode } from "../services/api";

type Positioned = TreeNode & { x: number; y: number };

export function ParseTree({ tree }: { tree: TreeNode | null }) {
  const nodes = useMemo(() => tree ? layout(tree) : [], [tree]);
  const byId = new Map(nodes.map((node) => [node.id, node]));

  function exportSvg() {
    const svg = document.querySelector("#parse-tree-svg");
    if (!svg) return;
    const blob = new Blob([new XMLSerializer().serializeToString(svg)], { type: "image/svg+xml" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = "parse-tree.svg";
    anchor.click();
    URL.revokeObjectURL(url);
  }

  if (!tree) {
    return (
      <section className="panel wide">
        <h2>Parse Tree</h2>
        <p className="muted">The parse tree appears after a successful table-driven parse.</p>
      </section>
    );
  }

  return (
    <section className="panel wide">
      <div className="panel-title-row">
        <h2>Parse Tree</h2>
        <button className="ghost" onClick={exportSvg}>Export SVG</button>
      </div>
      <svg id="parse-tree-svg" viewBox="0 0 1100 520" role="img">
        {nodes.flatMap((node) =>
          node.children.map((child) => {
            const target = byId.get(child.id);
            if (!target) return null;
            return <path key={`${node.id}-${child.id}`} d={`M ${node.x} ${node.y + 22} C ${node.x} ${node.y + 70}, ${target.x} ${target.y - 70}, ${target.x} ${target.y - 22}`} />;
          })
        )}
        {nodes.map((node) => (
          <g key={node.id} transform={`translate(${node.x}, ${node.y})`}>
            <rect x="-34" y="-20" width="68" height="40" rx="8" />
            <text textAnchor="middle" dominantBaseline="middle">{node.label}</text>
          </g>
        ))}
      </svg>
    </section>
  );
}

function layout(root: TreeNode): Positioned[] {
  const levels: TreeNode[][] = [];
  function visit(node: TreeNode, depth: number) {
    levels[depth] = levels[depth] ?? [];
    levels[depth].push(node);
    node.children.forEach((child) => visit(child, depth + 1));
  }
  visit(root, 0);
  return levels.flatMap((level, depth) =>
    level.map((node, index) => ({
      ...node,
      x: ((index + 1) * 1100) / (level.length + 1),
      y: 48 + depth * 86
    }))
  );
}
