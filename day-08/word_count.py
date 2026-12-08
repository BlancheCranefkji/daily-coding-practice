"""Day 8: 词频统计 (word frequency count)

统计一段文本里每个单词出现的次数，返回字典。
单词按小写归一化，只保留字母和数字。

运行方法：
    python3 day-08/word_count.py
"""


def count_words(text: str) -> dict[str, int]:
    """返回 text 中每个单词出现的次数（小写归一化）。"""
    counts: dict[str, int] = {}
    word = []
    for ch in text.lower():
        if ch.isalnum():
            word.append(ch)
        elif word:
            key = "".join(word)
            counts[key] = counts.get(key, 0) + 1
            word = []
    if word:
        key = "".join(word)
        counts[key] = counts.get(key, 0) + 1
    return counts


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """返回出现次数最多的前 n 个单词（次数相同按单词排序）。"""
    counts = count_words(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


if __name__ == "__main__":
    sample = "the cat sat on the mat, the cat slept"
    print(count_words(sample))
    print(most_common(sample, 2))

    # 自测
    assert count_words("") == {}
    assert count_words("hello") == {"hello": 1}
    assert count_words("Hello hello HELLO") == {"hello": 3}
    assert count_words("the cat sat on the mat, the cat slept") == {
        "the": 3, "cat": 2, "sat": 1, "on": 1, "mat": 1, "slept": 1,
    }
    assert count_words("a1 b2 a1") == {"a1": 2, "b2": 1}
    assert most_common("b a b a c", 2) == [("a", 2), ("b", 2)]
    assert most_common("one two three", 5) == [("one", 1), ("three", 1), ("two", 1)]
    print("All tests passed!")
