import { Analysis, GrammarView } from "../services/api";

export function GrammarSummary({ grammar }: { grammar: GrammarView }) {
  return (
    <section className="panel">
      <h2>Grammar</h2>
      <div className="badge-row">
        <span className="badge primary">Start {grammar.startSymbol}</span>
        {grammar.nonterminals.map((symbol) => (
          <span className="badge" key={symbol}>
            {symbol}
          </span>
        ))}
        {grammar.terminals.map((symbol) => (
          <span className="badge terminal" key={symbol}>
            {symbol}
          </span>
        ))}
      </div>
      <pre>{grammar.lines.join("\n")}</pre>
      {grammar.warnings.map((warning) => (
        <p className="warning" key={warning}>
          {warning}
        </p>
      ))}
    </section>
  );
}

export function TransformPanel({ title, grammar, steps }: { title: string; grammar: GrammarView; steps: Array<Record<string, unknown>> }) {
  return (
    <section className="panel">
      <h2>{title}</h2>
      <pre>{grammar.lines.join("\n")}</pre>
      <div className="step-list">
        {steps.length === 0 ? <span>No transformation required.</span> : steps.map((step, index) => <span key={index}>Step {index + 1}: {String(step.kind)} on {String(step.nonterminal)}</span>)}
      </div>
    </section>
  );
}

export function SetsPanel({ title, values, steps }: { title: string; values: Record<string, string[]>; steps: Array<Record<string, unknown>> }) {
  return (
    <section className="panel">
      <h2>{title}</h2>
      <div className="set-grid">
        {Object.entries(values).map(([key, value]) => (
          <div className="set-card" key={key}>
            <strong>{key}</strong>
            <span>{`{ ${value.join(", ")} }`}</span>
          </div>
        ))}
      </div>
      <div className="step-list compact">
        {steps.slice(0, 8).map((step, index) => (
          <span key={index}>Iter {String(step.iteration)}: add {(step.added as string[]).join(", ")} to {String(step.target)}</span>
        ))}
      </div>
    </section>
  );
}

export function TablePanel({ analysis }: { analysis: Analysis }) {
  const terminals = Object.values(analysis.table)[0] ? Object.keys(Object.values(analysis.table)[0]) : [];
  return (
    <section className="panel wide">
      <h2>LL(1) Parsing Table</h2>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>NT</th>
              {terminals.map((terminal) => (
                <th key={terminal}>{terminal}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {Object.entries(analysis.table).map(([nt, row]) => (
              <tr key={nt}>
                <th>{nt}</th>
                {terminals.map((terminal) => {
                  const entries = row[terminal] ?? [];
                  return <td className={entries.length > 1 ? "conflict" : entries.length ? "filled" : ""} key={terminal}>{entries.join(" / ")}</td>;
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {analysis.conflicts.length > 0 && (
        <div className="conflicts">
          {analysis.conflicts.map((conflict, index) => (
            <span key={index}>{String(conflict.type)} conflict at M[{String(conflict.nonterminal)}, {String(conflict.terminal)}]</span>
          ))}
        </div>
      )}
    </section>
  );
}
