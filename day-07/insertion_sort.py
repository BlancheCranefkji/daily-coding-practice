"""Day 7: 插入排序 (insertion sort)

对一个整数列表做升序插入排序，返回一个新的已排序列表，
不修改原列表。

运行方法：
    python3 day-07/insertion_sort.py
"""


def insertion_sort(items: list[int]) -> list[int]:
    """插入排序：每次把下一个数插入到前面已排好的部分里。"""
    result = list(items)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    nums = [5, 2, 9, 1, 7, 3]
    print(f"before: {nums}")
    print(f"after:  {insertion_sort(nums)}")

    # 自测
    assert insertion_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([4, 4, 1, 4]) == [1, 4, 4, 4]
    assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    original = [5, 2, 9, 1, 7, 3]
    assert insertion_sort(original) == [1, 2, 3, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7, 3]  # 原列表不被修改
    print("All tests passed!")
