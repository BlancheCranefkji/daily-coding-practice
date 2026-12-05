# Day 5: 二分查找 (Binary Search)

## 做法

`binary_search(sorted_list, target)` 在已排序的升序列表中查找目标值：

- 维护左右边界 `left` 和 `right`，每次取中间下标 `mid = (left + right) // 2`。
- 中间值等于目标就返回下标；小于目标就往右半边找；大于目标就往左半边找。
- 边界交叉还没找到，说明目标不在列表里，返回 -1。

时间复杂度 O(log n)，空间复杂度 O(1)。

## 运行方法

```bash
python3 day-05/binary_search.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
