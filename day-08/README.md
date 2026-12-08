# Day 8: 词频统计 (Word Frequency Count)

## 做法

`count_words(text)` 统计文本里每个单词出现的次数：

- 先把文本转成小写，逐字符扫描，只保留字母和数字作为单词的一部分。
- 遇到分隔符（空格、标点）就把当前攒下的单词记一次数。
- 用字典 `counts` 累计，`counts.get(key, 0) + 1`。

`most_common(text, n)` 在统计结果上按出现次数从多到少排序（次数相同按单词字母顺序），返回前 `n` 个。

时间复杂度 O(n)，空间复杂度 O(k)，k 是不同单词的数量。

## 运行方法

```bash
python3 day-08/word_count.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
