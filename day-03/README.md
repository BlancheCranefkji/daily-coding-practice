# Day 3: 素数判断 (Prime Check)

## 做法

`is_prime(n)` 先排除小于 2 的数和偶数（2 本身除外），
然后只试除到 `sqrt(n)` 的奇数：只要有一个能整除，`n` 就不是素数。

`primes_up_to(limit)` 用 `is_prime` 筛出所有 `<= limit` 的素数。

- 试除上限：`divisor * divisor <= n`，即试除到平方根为止。
- 只试奇数：偶数（除 2 外）都不可能是素数。

## 运行方法

```bash
python3 day-03/prime.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
