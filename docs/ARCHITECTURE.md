# Architecture

```text
React UI
  |
  | POST /analyze
  v
FastAPI
  |
  +-- grammar.reader        Parse and validate CFG text
  +-- algorithms.transform  Left recursion and left factoring
  +-- algorithms.sets       FIRST and FOLLOW fixed-point algorithms
  +-- algorithms.table      LL(1) parse table and conflicts
  +-- algorithms.simulator  Stack parser and parse tree
  +-- exports.spreadsheet   CSV and XLSX export
  +-- exports.tree          Parse-tree SVG export
```

## Data Flow

```text
CFG source
  -> parsed Grammar
  -> left recursion report
  -> grammar without left recursion
  -> factored grammar
  -> FIRST sets
  -> FOLLOW sets
  -> parsing table
  -> parser trace
  -> parse tree
```

## Algorithm Notes

Left recursion elimination follows the classic ordered non-terminal method. For each `Ai`, earlier non-terminals `Aj` are substituted first to expose indirect recursion, then immediate recursion is removed with a fresh helper non-terminal.

FIRST and FOLLOW use fixed-point iteration. Each step records the iteration, target set, and newly-added symbols so the frontend can explain the construction.

Table construction places `A -> alpha` under each terminal in `FIRST(alpha)`. If `alpha` is nullable, it also places the production under `FOLLOW(A)`. Multiple entries in the same cell are reported as LL(1) conflicts.
