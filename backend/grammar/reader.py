from __future__ import annotations

import re

from backend.grammar.model import EPSILON, Grammar, normalize_epsilon


ARROWS = ("->", "=>", "→", "::=")
COMMENT_RE = re.compile(r"(#.*$)|(//.*$)")


class GrammarSyntaxError(ValueError):
    pass


def parse_grammar(source: str) -> Grammar:
    productions: dict[str, list[list[str]]] = {}
    start_symbol: str | None = None
    warnings: list[str] = []

    for line_no, raw_line in enumerate(source.splitlines(), start=1):
        line = COMMENT_RE.sub("", raw_line).strip()
        if not line:
            continue

        arrow = next((token for token in ARROWS if token in line), None)
        if arrow is None:
            raise GrammarSyntaxError(f"Line {line_no}: expected an arrow such as -> or ::=.")

        left, right = [part.strip() for part in line.split(arrow, 1)]
        if not left:
            raise GrammarSyntaxError(f"Line {line_no}: missing non-terminal on the left side.")
        if " " in left:
            raise GrammarSyntaxError(f"Line {line_no}: left side must be a single non-terminal.")
        if not right:
            raise GrammarSyntaxError(f"Line {line_no}: missing production body.")

        if start_symbol is None:
            start_symbol = left
        productions.setdefault(left, [])

        for alternative in right.split("|"):
            symbols = [normalize_epsilon(token) for token in alternative.strip().split()]
            rhs = [EPSILON] if not symbols or symbols == [EPSILON] else [s for s in symbols if s != EPSILON]
            if rhs not in productions[left]:
                productions[left].append(rhs)
            else:
                warnings.append(f"Line {line_no}: duplicate production {left} -> {' '.join(rhs)} ignored.")

    if start_symbol is None:
        raise GrammarSyntaxError("No productions were found.")

    grammar = Grammar(productions, start_symbol, warnings)
    grammar.warnings.extend(find_reachability_warnings(grammar))
    return grammar


def find_reachability_warnings(grammar: Grammar) -> list[str]:
    reachable = {grammar.start_symbol}
    changed = True
    while changed:
        changed = False
        for left in list(reachable):
            for rhs in grammar.productions.get(left, []):
                for symbol in rhs:
                    if symbol in grammar.productions and symbol not in reachable:
                        reachable.add(symbol)
                        changed = True

    warnings = []
    for nonterminal in grammar.nonterminals:
        if nonterminal not in reachable:
            warnings.append(f"{nonterminal} is unreachable from start symbol {grammar.start_symbol}.")
    return warnings
