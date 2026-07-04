from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


EPSILON = "ε"
ENDMARK = "$"


@dataclass
class Grammar:
    productions: dict[str, list[list[str]]]
    start_symbol: str
    warnings: list[str] = field(default_factory=list)

    @property
    def nonterminals(self) -> list[str]:
        return list(self.productions.keys())

    @property
    def terminals(self) -> list[str]:
        nts = set(self.productions)
        terms: set[str] = set()
        for alternatives in self.productions.values():
            for rhs in alternatives:
                for symbol in rhs:
                    if symbol != EPSILON and symbol not in nts:
                        terms.add(symbol)
        return sorted(terms)

    def clone(self) -> "Grammar":
        return Grammar(
            {left: [rhs[:] for rhs in alternatives] for left, alternatives in self.productions.items()},
            self.start_symbol,
            self.warnings[:],
        )

    def add_production(self, left: str, rhs: Iterable[str]) -> None:
        self.productions.setdefault(left, [])
        candidate = list(rhs) or [EPSILON]
        if candidate not in self.productions[left]:
            self.productions[left].append(candidate)

    def as_lines(self) -> list[str]:
        lines: list[str] = []
        for left, alternatives in self.productions.items():
            rhs = [" ".join(symbols) if symbols != [EPSILON] else EPSILON for symbols in alternatives]
            lines.append(f"{left} -> {' | '.join(rhs)}")
        return lines


def normalize_epsilon(symbol: str) -> str:
    return EPSILON if symbol.strip() in {"ε", "eps", "epsilon", "lambda", "λ", "e"} else symbol.strip()
