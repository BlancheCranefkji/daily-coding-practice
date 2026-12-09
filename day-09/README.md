# Day 9: 变位词检查 (Anagram Check)

## 做法

`is_anagram(first, second)` 判断两个字符串是不是变位词：

- 先把字符串转成小写，逐字符扫描，只保留字母和数字，忽略空格和标点。
- 用字典 `_normalize(text)` 统计每个字符出现的次数。
- 两个字符串的计数字典相等，就是变位词；否则不是。

时间复杂度 O(n + m)，空间复杂度 O(k)，k 是不同字符的数量。

## 运行方法

```bash
python3 day-09/anagram.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
