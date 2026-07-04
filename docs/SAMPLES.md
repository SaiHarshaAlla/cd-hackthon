# Sample Grammars

## LL(1) Expression

```text
E -> T E'
E' -> + T E' | epsilon
T -> F T'
T' -> * F T' | epsilon
F -> ( E ) | id
```

Input:

```text
id + id * id
```

## Left Recursion

```text
E -> E + T | T
T -> T * F | F
F -> ( E ) | id
```

## Left Factoring

```text
S -> if E then S else S | if E then S | id
E -> true | false
```

## LL(1) Conflict

```text
S -> a A | a B
A -> c
B -> d
```

