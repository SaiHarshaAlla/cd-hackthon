from __future__ import annotations

from backend.algorithms.sets import first_sets, follow_sets
from backend.algorithms.simulator import simulate_parse
from backend.algorithms.table import build_ll1_table
from backend.algorithms.transform import detect_left_recursion, eliminate_left_recursion, left_factor
from backend.grammar.reader import parse_grammar


def analyze(source: str, test_string: str = "") -> dict:
    original = parse_grammar(source)
    detection = detect_left_recursion(original)
    no_recursion, recursion_steps = eliminate_left_recursion(original)
    factored, factoring_steps = left_factor(no_recursion)
    first, first_steps = first_sets(factored)
    follow, follow_steps = follow_sets(factored, first)
    table, conflicts = build_ll1_table(factored, first, follow)
    parse_steps, tree, accepted = simulate_parse(factored, table, test_string) if test_string.strip() else ([], None, False)

    return {
        "original": serialize_grammar(original),
        "leftRecursion": detection,
        "withoutLeftRecursion": serialize_grammar(no_recursion),
        "leftRecursionSteps": recursion_steps,
        "factored": serialize_grammar(factored),
        "factoringSteps": factoring_steps,
        "first": serialize_sets(first),
        "firstSteps": first_steps,
        "follow": serialize_sets(follow),
        "followSteps": follow_steps,
        "table": table,
        "conflicts": conflicts,
        "parse": {"steps": parse_steps, "tree": tree, "accepted": accepted},
    }


def serialize_grammar(grammar) -> dict:
    return {
        "startSymbol": grammar.start_symbol,
        "nonterminals": grammar.nonterminals,
        "terminals": grammar.terminals,
        "productions": {left: [" ".join(rhs) for rhs in alternatives] for left, alternatives in grammar.productions.items()},
        "lines": grammar.as_lines(),
        "warnings": grammar.warnings,
    }


def serialize_sets(values: dict[str, set[str]]) -> dict[str, list[str]]:
    return {key: sorted(value) for key, value in values.items()}
