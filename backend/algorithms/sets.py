from __future__ import annotations

from backend.grammar.model import ENDMARK, EPSILON, Grammar


def first_sets(grammar: Grammar) -> tuple[dict[str, set[str]], list[dict]]:
    first: dict[str, set[str]] = {nt: set() for nt in grammar.nonterminals}
    steps: list[dict] = []
    changed = True
    iteration = 0

    while changed:
        changed = False
        iteration += 1
        for left, alternatives in grammar.productions.items():
            for rhs in alternatives:
                before = set(first[left])
                additions = first_of_sequence(rhs, first, grammar)
                first[left].update(additions)
                if first[left] != before:
                    changed = True
                    steps.append({"iteration": iteration, "target": left, "production": [left, rhs], "added": sorted(first[left] - before)})

    return first, steps


def first_of_sequence(sequence: list[str], first: dict[str, set[str]], grammar: Grammar) -> set[str]:
    if not sequence or sequence == [EPSILON]:
        return {EPSILON}

    output: set[str] = set()
    for symbol in sequence:
        if symbol == EPSILON:
            output.add(EPSILON)
            break
        if symbol not in grammar.productions:
            output.add(symbol)
            break
        output.update(first[symbol] - {EPSILON})
        if EPSILON not in first[symbol]:
            break
    else:
        output.add(EPSILON)
    return output


def follow_sets(grammar: Grammar, first: dict[str, set[str]]) -> tuple[dict[str, set[str]], list[dict]]:
    follow: dict[str, set[str]] = {nt: set() for nt in grammar.nonterminals}
    follow[grammar.start_symbol].add(ENDMARK)
    steps = [{"iteration": 0, "target": grammar.start_symbol, "added": [ENDMARK], "reason": "Start symbol gets end marker."}]
    changed = True
    iteration = 0

    while changed:
        changed = False
        iteration += 1
        for left, alternatives in grammar.productions.items():
            for rhs in alternatives:
                for index, symbol in enumerate(rhs):
                    if symbol not in grammar.productions:
                        continue
                    trailer = rhs[index + 1 :]
                    additions = first_of_sequence(trailer, first, grammar) if trailer else {EPSILON}
                    direct = additions - {EPSILON}
                    before = set(follow[symbol])
                    follow[symbol].update(direct)
                    if EPSILON in additions:
                        follow[symbol].update(follow[left])
                    delta = follow[symbol] - before
                    if delta:
                        changed = True
                        reason = f"From {left} -> {' '.join(rhs)}"
                        steps.append({"iteration": iteration, "target": symbol, "added": sorted(delta), "reason": reason})

    return follow, steps
