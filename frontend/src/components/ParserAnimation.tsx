import { Pause, RotateCcw, SkipBack, SkipForward } from "lucide-react";
import { useEffect, useState } from "react";
import { ParseStep } from "../services/api";

export function ParserAnimation({ steps, accepted }: { steps: ParseStep[]; accepted: boolean }) {
  const [index, setIndex] = useState(0);
  const step = steps[index];

  useEffect(() => setIndex(0), [steps]);

  if (!steps.length) {
    return (
      <section className="panel">
        <h2>Parsing Animation</h2>
        <p className="muted">Enter a test string and run analysis to animate the parser.</p>
      </section>
    );
  }

  return (
    <section className="panel">
      <h2>Parsing Animation</h2>
      <div className="status-line">
        <span className={accepted ? "ok" : "warning"}>{accepted ? "Accepted" : "Not accepted"}</span>
        <span>Step {index + 1} / {steps.length}</span>
      </div>
      <div className="parse-grid">
        <div><strong>Stack</strong><code>{step.stack.join(" ")}</code></div>
        <div><strong>Input</strong><code>{step.input.join(" ")}</code></div>
        <div><strong>Action</strong><code>{step.action}</code></div>
      </div>
      <div className="player">
        <button onClick={() => setIndex(0)} title="Restart"><RotateCcw size={18} /></button>
        <button onClick={() => setIndex(Math.max(0, index - 1))} title="Previous"><SkipBack size={18} /></button>
        <button onClick={() => setIndex(Math.min(steps.length - 1, index + 1))} title="Next"><SkipForward size={18} /></button>
        <button title="Pause"><Pause size={18} /></button>
      </div>
    </section>
  );
}
