from backend.algorithms.pipeline import analyze
from backend.algorithms.sets import first_sets, follow_sets
from backend.algorithms.transform import detect_left_recursion, eliminate_left_recursion, left_factor
from backend.grammar.model import EPSILON
from backend.grammar.reader import parse_grammar


def test_parse_and_symbols():
    grammar = parse_grammar("S -> A b | c\nA -> epsilon | a")
    assert grammar.start_symbol == "S"
    assert set(grammar.terminals) == {"a", "b", "c"}


def test_immediate_left_recursion_eliminated():
    grammar = parse_grammar("E -> E + T | T\nT -> id")
    transformed, _ = eliminate_left_recursion(grammar)
    assert all(rhs[0] != left for left, alternatives in transformed.productions.items() for rhs in alternatives if rhs[0] != EPSILON)
    assert "E'" in transformed.productions


def test_indirect_left_recursion_detected_and_eliminated():
    grammar = parse_grammar("A -> B a | c\nB -> A b | d")
    detected = detect_left_recursion(grammar)
    assert detected["indirect"]
    transformed, _ = eliminate_left_recursion(grammar)
    assert all(not (rhs and rhs[0] == left) for left, alternatives in transformed.productions.items() for rhs in alternatives)


def test_left_factoring():
    grammar = parse_grammar("S -> if E then S else S | if E then S | id")
    factored, steps = left_factor(grammar)
    assert steps
    assert any(name.startswith("S'") for name in factored.productions)


def test_first_follow_with_epsilon():
    grammar = parse_grammar("S -> A b\nA -> a | epsilon")
    first, _ = first_sets(grammar)
    follow, _ = follow_sets(grammar, first)
    assert first["A"] == {"a", EPSILON}
    assert "b" in follow["A"]


def test_full_pipeline_accepts_ll1_expression():
    source = "E -> T E'\nE' -> + T E' | epsilon\nT -> F T'\nT' -> * F T' | epsilon\nF -> ( E ) | id"
    result = analyze(source, "id + id * id")
    assert not result["conflicts"]
    assert result["parse"]["accepted"] is True


def test_conflict_detection():
    result = analyze("S -> A | B\nA -> a\nB -> a", "a")
    assert result["conflicts"]
