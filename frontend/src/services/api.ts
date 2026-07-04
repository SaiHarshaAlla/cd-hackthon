export type GrammarView = {
  startSymbol: string;
  nonterminals: string[];
  terminals: string[];
  productions: Record<string, string[]>;
  lines: string[];
  warnings: string[];
};

export type ParseStep = {
  step: number;
  stack: string[];
  input: string[];
  lookahead: string;
  action: string;
};

export type TreeNode = {
  id: string;
  label: string;
  children: TreeNode[];
};

export type Analysis = {
  original: GrammarView;
  leftRecursion: { immediate: string[]; indirect: string[] };
  withoutLeftRecursion: GrammarView;
  leftRecursionSteps: Array<Record<string, unknown>>;
  factored: GrammarView;
  factoringSteps: Array<Record<string, unknown>>;
  first: Record<string, string[]>;
  firstSteps: Array<Record<string, unknown>>;
  follow: Record<string, string[]>;
  followSteps: Array<Record<string, unknown>>;
  table: Record<string, Record<string, string[]>>;
  conflicts: Array<Record<string, unknown>>;
  parse: { steps: ParseStep[]; tree: TreeNode | null; accepted: boolean };
};

export async function analyze(grammar: string, testString: string): Promise<Analysis> {
  const response = await fetch("/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ grammar, test_string: testString })
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Analysis failed." }));
    throw new Error(error.detail ?? "Analysis failed.");
  }
  const payload = await response.json();
  return payload.result;
}

type ExportKind = "table" | "sets" | "tree";
type ExportFormat = "csv" | "xlsx" | "json" | "svg";

export async function downloadExport(grammar: string, testString: string, kind: ExportKind, format: ExportFormat) {
  const response = await fetch(`/api/export/${kind}.${format}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ grammar, test_string: testString })
  });
  if (!response.ok) {
    throw new Error(`Could not export ${kind}.${format}`);
  }
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = `${kind === "sets" ? "first-follow" : `parse-${kind}`}.${format}`;
  anchor.click();
  URL.revokeObjectURL(url);
}
