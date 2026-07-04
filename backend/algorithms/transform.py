from __future__ import annotations

from collections import defaultdict

from backend.grammar.model import EPSILON, Grammar


def fresh_nonterminal(base: str, existing: set[str]) -> str:
    candidate = f"{base}'"
    while candidate in existing:
        candidate += "'"
    existing.add(candidate)
    return candidate


def detect_left_recursion(grammar: Grammar) -> dict[str, list[str]]:
    immediate: list[str] = []
    indirect: list[str] = []

    for left, alternatives in grammar.productions.items():
        if any(rhs and rhs[0] == left for rhs in alternatives):
            immediate.append(left)

    graph = {left: {rhs[0] for rhs in alternatives if rhs and rhs[0] in grammar.productions} for left, alternatives in grammar.productions.items()}
    for start in grammar.nonterminals:
        stack = [(start, [start])]
        seen: set[tuple[str, str]] = set()
        while stack:
            current, path = stack.pop()
            for nxt in graph.get(current, set()):
                edge = (current, nxt)
                if edge in seen:
                    continue
                seen.add(edge)
                if nxt == start and len(path) > 1:
                    indirect.append(" -> ".join(path + [nxt]))
                elif nxt not in path:
                    stack.append((nxt, path + [nxt]))

    return {"immediate": sorted(set(immediate)), "indirect": sorted(set(indirect))}


def eliminate_left_recursion(grammar: Grammar) -> tuple[Grammar, list[dict]]:
    result = grammar.clone()
    ordered = result.nonterminals[:]
    steps: list[dict] = []

    for i, ai in enumerate(ordered):
        for aj in ordered[:i]:
            replaced: list[list[str]] = []
            changed = False
            for rhs in result.productions[ai]:
                if rhs and rhs[0] == aj:
                    suffix = rhs[1:]
                    for delta in result.productions[aj]:
                        replaced.append(([] if delta == [EPSILON] else delta) + suffix or [EPSILON])
                    changed = True
                else:
                    replaced.append(rhs)
            if changed:
                result.productions[ai] = _dedupe(replaced)
                steps.append({"kind": "indirect", "nonterminal": ai, "via": aj, "after": result.as_lines()})

        recursive = [rhs[1:] or [EPSILON] for rhs in result.productions[ai] if rhs and rhs[0] == ai]
        base = [rhs for rhs in result.productions[ai] if not (rhs and rhs[0] == ai)]
        if recursive:
            existing = set(result.productions)
            helper = fresh_nonterminal(ai, existing)
            ordered.append(helper)
            result.productions[ai] = []
            for beta in base or [[EPSILON]]:
                prefix = [] if beta == [EPSILON] else beta
                result.add_production(ai, prefix + [helper])
            result.productions[helper] = []
            for alpha in recursive:
                prefix = [] if alpha == [EPSILON] else alpha
                result.add_production(helper, prefix + [helper])
            result.add_production(helper, [EPSILON])
            steps.append({"kind": "immediate", "nonterminal": ai, "helper": helper, "after": result.as_lines()})

    return result, steps


def left_factor(grammar: Grammar) -> tuple[Grammar, list[dict]]:
    result = grammar.clone()
    steps: list[dict] = []
    changed = True
    while changed:
        changed = False
        for left in list(result.productions):
            groups: dict[str, list[list[str]]] = defaultdict(list)
            for rhs in result.productions[left]:
                key = rhs[0] if rhs else EPSILON
                groups[key].append(rhs)
            group = next((items for key, items in groups.items() if key != EPSILON and len(items) > 1), None)
            if not group:
                continue

            prefix = _longest_common_prefix(group)
            if not prefix:
                continue

            existing = set(result.productions)
            helper = fresh_nonterminal(left, existing)
            remaining = [rhs for rhs in result.productions[left] if rhs not in group]
            result.productions[left] = _dedupe(remaining + [prefix + [helper]])
            result.productions[helper] = []
            for rhs in group:
                suffix = rhs[len(prefix):] or [EPSILON]
                result.add_production(helper, suffix)
            steps.append({"kind": "factor", "nonterminal": left, "helper": helper, "prefix": prefix, "after": result.as_lines()})
            changed = True
            break
    return result, steps


def _longest_common_prefix(group: list[list[str]]) -> list[str]:
    prefix: list[str] = []
    for symbols in zip(*group):
        if len(set(symbols)) == 1:
            prefix.append(symbols[0])
        else:
            break
    return prefix


def _dedupe(alternatives: list[list[str]]) -> list[list[str]]:
    unique: list[list[str]] = []
    for rhs in alternatives:
        normalized = rhs or [EPSILON]
        if normalized not in unique:
            unique.append(normalized)
    return unique
