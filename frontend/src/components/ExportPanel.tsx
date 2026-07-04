import { Download, FileJson, FileSpreadsheet, GitBranch } from "lucide-react";

type Props = {
  onExport: (kind: "table" | "sets" | "tree", format: "csv" | "xlsx" | "json" | "svg") => void;
  hasTree: boolean;
};

export function ExportPanel({ onExport, hasTree }: Props) {
  return (
    <section className="panel wide">
      <h2>Exports</h2>
      <div className="export-grid">
        <button className="ghost" onClick={() => onExport("table", "csv")}>
          <Download size={18} /> Table CSV
        </button>
        <button className="ghost" onClick={() => onExport("table", "xlsx")}>
          <FileSpreadsheet size={18} /> Table XLSX
        </button>
        <button className="ghost" onClick={() => onExport("sets", "csv")}>
          <Download size={18} /> FIRST/FOLLOW CSV
        </button>
        <button className="ghost" onClick={() => onExport("sets", "xlsx")}>
          <FileSpreadsheet size={18} /> FIRST/FOLLOW XLSX
        </button>
        <button className="ghost" onClick={() => onExport("tree", "json")} disabled={!hasTree}>
          <FileJson size={18} /> Tree JSON
        </button>
        <button className="ghost" onClick={() => onExport("tree", "svg")} disabled={!hasTree}>
          <GitBranch size={18} /> Tree SVG
        </button>
      </div>
    </section>
  );
}
