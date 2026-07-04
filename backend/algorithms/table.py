from __future__ import annotations

from backend.algorithms.sets import first_of_sequence
from backend.grammar.model import ENDMARK, EPSILON, Grammar


def build_ll1_table(grammar: Grammar, first: dict[str, set[str]], follow: dict[str, set[str]]) -> tuple[dict[str, dict[str, list[str]]], list[dict]]:
    terminals = grammar.terminals + [ENDMARK]
    table: dict[str, dict[str, list[str]]] = {nt: {terminal: [] for terminal in terminals} for nt in grammar.nonterminals}
    conflicts: list[dict] = []

    for left, alternatives in grammar.productions.items():
        for rhs in alternatives:
            first_alpha = first_of_sequence(rhs, first, grammar)
            targets = set(first_alpha - {EPSILON})
            if EPSILON in first_alpha:
                targets.update(follow[left])
            for terminal in sorted(targets):
                entry = f"{left} -> {' '.join(rhs)}"
                if table[left].setdefault(terminal, []) and entry not in table[left][terminal]:
                    conflicts.append(
                        {
                            "nonterminal": left,
                            "terminal": terminal,
                            "existing": table[left][terminal][:],
                            "incoming": entry,
                            "type": "FIRST/FOLLOW" if EPSILON in first_alpha and terminal in follow[left] else "FIRST/FIRST",
                        }
                    )
                if entry not in table[left][terminal]:
                    table[left][terminal].append(entry)
    return table, conflicts
