# Day 7: 插入排序 (Insertion Sort)

## 做法

`insertion_sort(items)` 对整数列表做升序插入排序，返回新列表，不修改原列表：

- 从第二个元素开始，每次取一个数，在前面已排好的部分里从后往前找位置。
- 比它大的数依次往后挪一位，空出来的位置放下这个数。
- 全部元素处理完，列表就排好了。

时间复杂度 O(n²)，空间复杂度 O(n)（复制了一份列表）。

## 运行方法

```bash
python3 day-07/insertion_sort.py
```

输出示例结果，并运行内置 `assert` 自测，全部通过会打印 `All tests passed!`。
