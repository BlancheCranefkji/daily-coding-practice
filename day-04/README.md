# Day 4: 斐波那契数列 (Fibonacci Sequence)

## 做法

`fibonacci(n)` 从 `F(0) = 0, F(1) = 1` 开始迭代：每一步把 `(a, b)` 换成
`(b, a + b)`，循环 `n` 次后 `a` 就是第 `n` 个斐波那契数。
只用两个变量，不需要递归，也不会重复计算。

`fibonacci_list(count)` 用 `fibonacci` 生成数列的前 `count` 项。

- 负数输入会抛出 `ValueError`。
- 时间复杂度 O(n)，空间复杂度 O(1)（单个数）。

## 运行方法

```bash
python3 day-04/fibonacci.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
