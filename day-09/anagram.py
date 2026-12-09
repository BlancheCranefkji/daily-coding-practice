"""Day 9: 变位词检查 (anagram check)

判断两个字符串是不是变位词：字母相同、个数相同，只是顺序不同。
比较前忽略空格和大小写，只保留字母和数字。

运行方法：
    python3 day-09/anagram.py
"""


def _normalize(text: str) -> dict[str, int]:
    """返回 text 里每个字母/数字出现的次数（小写归一化，忽略空格标点）。"""
    counts: dict[str, int] = {}
    for ch in text.lower():
        if ch.isalnum():
            counts[ch] = counts.get(ch, 0) + 1
    return counts


def is_anagram(first: str, second: str) -> bool:
    """两个字符串字母及个数都相同则返回 True，否则 False。"""
    return _normalize(first) == _normalize(second)


if __name__ == "__main__":
    print(is_anagram("listen", "silent"))
    print(is_anagram("hello", "world"))

    # 自测
    assert is_anagram("listen", "silent")
    assert is_anagram("Listen", "Silent")
    assert is_anagram("a gentleman", "elegant man")
    assert is_anagram("Tom Marvolo Riddle", "I am Lord Voldemort")
    assert is_anagram("", "")
    assert is_anagram("a1", "1a")
    assert not is_anagram("hello", "world")
    assert not is_anagram("apple", "apples")
    assert not is_anagram("anagram", "nagaramx")
    assert not is_anagram("rat", "car")
    print("All tests passed!")
