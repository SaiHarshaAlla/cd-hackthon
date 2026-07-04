import { motion } from "framer-motion";
import { useEffect, useState } from "react";
import { ExportPanel } from "./components/ExportPanel";
import { GrammarInput } from "./components/GrammarInput";
import { GrammarSummary, SetsPanel, TablePanel, TransformPanel } from "./components/Panels";
import { ParserAnimation } from "./components/ParserAnimation";
import { ParseTree } from "./graph/ParseTree";
import { Analysis, analyze, downloadExport } from "./services/api";
import { samples } from "./services/samples";

const initial = samples["LL(1) Expression"];
const STORAGE_KEY = "parseviz-workspace";

export function App() {
  const savedWorkspace = readWorkspace();
  const [grammar, setGrammar] = useState(savedWorkspace?.grammar ?? initial.grammar);
  const [testString, setTestString] = useState(savedWorkspace?.testString ?? initial.input);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    setError("");
    try {
      setAnalysis(await analyze(grammar, testString));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Analysis failed.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    run();
  }, []);

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ grammar, testString }));
  }, [grammar, testString]);

  useEffect(() => {
    function handleShortcut(event: KeyboardEvent) {
      if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
        event.preventDefault();
        run();
      }
    }
    window.addEventListener("keydown", handleShortcut);
    return () => window.removeEventListener("keydown", handleShortcut);
  }, [grammar, testString]);

  return (
    <main>
      <GrammarInput
        grammar={grammar}
        testString={testString}
        loading={loading}
        onGrammar={setGrammar}
        onTestString={setTestString}
        onAnalyze={run}
        onSample={(nextGrammar, input) => {
          setGrammar(nextGrammar);
          setTestString(input);
        }}
        onExport={(kind, format) => downloadExport(grammar, testString, kind, format).catch((err) => setError(err instanceof Error ? err.message : "Export failed."))}
      />
      {error && <div className="toast">{error}</div>}
      {analysis && (
        <motion.div className="dashboard" initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}>
          <GrammarSummary grammar={analysis.original} />
          <section className="panel">
            <h2>Left Recursion</h2>
            <div className="badge-row">
              {analysis.leftRecursion.immediate.length === 0 && analysis.leftRecursion.indirect.length === 0 ? <span className="badge primary">None detected</span> : null}
              {analysis.leftRecursion.immediate.map((item) => <span className="badge danger" key={item}>Immediate {item}</span>)}
              {analysis.leftRecursion.indirect.map((item) => <span className="badge danger" key={item}>Indirect {item}</span>)}
            </div>
          </section>
          <TransformPanel title="After Left Recursion Elimination" grammar={analysis.withoutLeftRecursion} steps={analysis.leftRecursionSteps} />
          <TransformPanel title="After Left Factoring" grammar={analysis.factored} steps={analysis.factoringSteps} />
          <SetsPanel title="FIRST Sets" values={analysis.first} steps={analysis.firstSteps} />
          <SetsPanel title="FOLLOW Sets" values={analysis.follow} steps={analysis.followSteps} />
          <TablePanel analysis={analysis} />
          <ExportPanel
            hasTree={Boolean(analysis.parse.tree)}
            onExport={(kind, format) => downloadExport(grammar, testString, kind, format).catch((err) => setError(err instanceof Error ? err.message : "Export failed."))}
          />
          <ParserAnimation steps={analysis.parse.steps} accepted={analysis.parse.accepted} />
          <ParseTree tree={analysis.parse.tree} />
          <section className="panel wide">
            <h2>Algorithm Notes</h2>
            <div className="notes">
              <p>Pipeline: remove left recursion, factor common prefixes, compute fixed-point FIRST and FOLLOW sets, fill M[A,a], then drive a stack parser with the end marker.</p>
              <p>Conflicts expose non-LL(1) choices: FIRST/FIRST when two alternatives compete on a lookahead, and FIRST/FOLLOW when an epsilon alternative collides with a follower.</p>
            </div>
          </section>
        </motion.div>
      )}
    </main>
  );
}

function readWorkspace(): { grammar: string; testString: string } | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}
