export const samples = {
  "LL(1) Expression": {
    grammar: "E -> T E'\nE' -> + T E' | epsilon\nT -> F T'\nT' -> * F T' | epsilon\nF -> ( E ) | id",
    input: "id + id * id"
  },
  "Left Recursion": {
    grammar: "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id",
    input: "id + id"
  },
  "Indirect Recursion": {
    grammar: "A -> B a | c\nB -> A b | d",
    input: "c a"
  },
  "Left Factoring": {
    grammar: "S -> if E then S else S | if E then S | id\nE -> true | false",
    input: "if true then id"
  },
  "Epsilon Grammar": {
    grammar: "S -> A B\nA -> a | epsilon\nB -> b | epsilon",
    input: "a b"
  },
  "LL(1) Conflict": {
    grammar: "S -> A | B\nA -> a\nB -> a",
    input: "a"
  },
  "Assignment": {
    grammar: "Stmt -> id = Expr\nExpr -> Term Expr'\nExpr' -> + Term Expr' | epsilon\nTerm -> id | num",
    input: "id = num + id"
  },
  "Boolean": {
    grammar: "B -> T B'\nB' -> or T B' | epsilon\nT -> F T'\nT' -> and F T' | epsilon\nF -> not F | true | false | ( B )",
    input: "true and not false"
  }
};
