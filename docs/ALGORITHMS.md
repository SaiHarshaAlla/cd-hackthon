# Algorithms

## Left Recursion

For a production group:

```text
A -> A alpha | beta
```

ParseViz creates:

```text
A  -> beta A'
A' -> alpha A' | ε
```

Indirect recursion is handled by substituting previous non-terminals in declaration order before applying the immediate-recursion rule.

Complexity is roughly `O(N * P * R)` for `N` non-terminals, `P` productions, and replacement size `R`.

## Left Factoring

Alternatives with the same longest common prefix are grouped:

```text
A -> alpha beta1 | alpha beta2
```

becomes:

```text
A  -> alpha A'
A' -> beta1 | beta2
```

The process repeats until no factorable group remains.

## FIRST

FIRST is computed until no set changes:

- Terminal starts add themselves.
- Nullable symbols allow scanning to continue.
- If all symbols in a sequence are nullable, `ε` is added.

## FOLLOW

FOLLOW starts with `$` in the start symbol. For each `A -> alpha B beta`:

- Add `FIRST(beta) - {ε}` to `FOLLOW(B)`.
- If `beta` is nullable or missing, add `FOLLOW(A)` to `FOLLOW(B)`.

## LL(1) Table

For every `A -> alpha`:

- Fill `M[A, a]` for each `a` in `FIRST(alpha) - {ε}`.
- If `ε` is in `FIRST(alpha)`, fill `M[A, b]` for each `b` in `FOLLOW(A)`.
- More than one production in a cell is a conflict.

