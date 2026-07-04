from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from backend.grammar.model import ENDMARK, EPSILON, Grammar


@dataclass
class TreeNode:
    id: str
    label: str
    children: list["TreeNode"] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {"id": self.id, "label": self.label, "children": [child.as_dict() for child in self.children]}


def tokenize_input(text: str) -> list[str]:
    return [token for token in text.strip().split() if token]


def simulate_parse(grammar: Grammar, table: dict[str, dict[str, list[str]]], text: str, max_steps: int = 500) -> tuple[list[dict], dict | None, bool]:
    tokens = tokenize_input(text) + [ENDMARK]
    stack = [ENDMARK, grammar.start_symbol]
    root = TreeNode(str(uuid4()), grammar.start_symbol)
    node_stack: list[TreeNode | None] = [None, root]
    pointer = 0
    steps: list[dict] = []
    accepted = False

    for step_no in range(max_steps):
        top = stack.pop()
        node = node_stack.pop()
        lookahead = tokens[pointer] if pointer < len(tokens) else ENDMARK

        snapshot = {"step": step_no, "stack": stack[:] + [top], "input": tokens[pointer:], "lookahead": lookahead, "action": ""}

        if top == ENDMARK and lookahead == ENDMARK:
            snapshot["action"] = "Accept"
            steps.append(snapshot)
            accepted = True
            break
        if top == EPSILON:
            snapshot["action"] = "Reduce epsilon"
            steps.append(snapshot)
            continue
        if top not in grammar.productions:
            if top == lookahead:
                pointer += 1
                snapshot["action"] = f"Match {top}"
            else:
                snapshot["action"] = f"Error: expected {top}, found {lookahead}"
                steps.append(snapshot)
                break
            steps.append(snapshot)
            continue

        entries = table.get(top, {}).get(lookahead, [])
        if len(entries) != 1:
            snapshot["action"] = f"Error: no unique table entry for M[{top}, {lookahead}]"
            steps.append(snapshot)
            break

        _, rhs_text = entries[0].split(" -> ", 1)
        rhs = rhs_text.split()
        snapshot["action"] = f"Apply {entries[0]}"
        if node is not None:
            node.children = [TreeNode(str(uuid4()), symbol) for symbol in rhs]
        for child in reversed(node.children if node is not None else []):
            if child.label != EPSILON:
                stack.append(child.label)
                node_stack.append(child)
        steps.append(snapshot)

    else:
        steps.append({"step": max_steps, "stack": stack, "input": tokens[pointer:], "lookahead": tokens[pointer], "action": "Stopped: possible infinite derivation."})

    return steps, root.as_dict(), accepted
