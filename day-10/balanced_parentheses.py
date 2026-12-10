"""Day 10: balanced parentheses check with a stack.

A stack is a last-in, first-out structure: the most recently opened
bracket must be the first one closed. That is exactly what this
check needs.
"""


def is_balanced(text):
    """Return True if every bracket in *text* is correctly closed.

    The three bracket pairs are (), [] and {}. Other characters
    are ignored, so ``a + (b * c)`` counts as balanced.
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_balanced("")
    assert is_balanced("()")
    assert is_balanced("([])")
    assert is_balanced("{[()]}")
    assert is_balanced("a + (b * c)")
    assert not is_balanced("([)]")
    assert not is_balanced("(((")
    assert not is_balanced("())")
    assert not is_balanced("]")
    assert not is_balanced("{[}")
    print("All tests passed.")
    for example in ["()", "{[()]}", "([)]", "a + (b * c)"]:
        print(f"{example!r}: {is_balanced(example)}")
