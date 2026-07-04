import { Download, Play } from "lucide-react";
import { samples } from "../services/samples";

type Props = {
  grammar: string;
  testString: string;
  loading: boolean;
  onGrammar: (value: string) => void;
  onTestString: (value: string) => void;
  onAnalyze: () => void;
  onSample: (grammar: string, input: string) => void;
  onExport: (kind: "table" | "sets" | "tree", format: "csv" | "xlsx" | "json" | "svg") => void;
};

export function GrammarInput(props: Props) {
  return (
    <section className="input-shell">
      <div className="toolbar">
        <div>
          <h1>ParseViz</h1>
          <p>Interactive LL(1) grammar explorer</p>
          <p className="hint">Autosaved workspace. Press Ctrl+Enter to analyze.</p>
        </div>
        <select
          aria-label="Sample grammar"
          onChange={(event) => {
            const sample = samples[event.target.value as keyof typeof samples];
            if (sample) props.onSample(sample.grammar, sample.input);
          }}
          defaultValue=""
        >
          <option value="" disabled>
            Samples
          </option>
          {Object.keys(samples).map((name) => (
            <option key={name} value={name}>
              {name}
            </option>
          ))}
        </select>
      </div>
      <textarea value={props.grammar} onChange={(event) => props.onGrammar(event.target.value)} spellCheck={false} />
      <div className="run-row">
        <input value={props.testString} onChange={(event) => props.onTestString(event.target.value)} placeholder="Test string, tokens separated by spaces" />
        <button onClick={props.onAnalyze} disabled={props.loading}>
          <Play size={18} /> {props.loading ? "Analyzing" : "Analyze"}
        </button>
        <button className="ghost" onClick={() => props.onExport("table", "csv")}>
          <Download size={18} /> Table CSV
        </button>
      </div>
    </section>
  );
}
