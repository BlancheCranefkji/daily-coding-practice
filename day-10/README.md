# Day 10: Balanced Parentheses

Check whether the brackets in a string are correctly matched, using a stack.

## Approach

- Scan the string once, from left to right.
- Push every opening bracket `(`, `[`, `{` onto a stack.
- On a closing bracket `)`, `]`, `}`, pop the stack: the popped bracket
  must be the matching opener, otherwise the string is unbalanced.
- Other characters are ignored.
- At the end the string is balanced only if the stack is empty, so
  there is no unclosed opening bracket left.

Time complexity is O(n) and space complexity is O(n), where n is the
length of the string.

## Run

```bash
python3 day-10/balanced_parentheses.py
```

The script runs its own `assert` self-tests and prints a few examples.
Expected output starts with `All tests passed.`
