"""Day 6: 冒泡排序 (bubble sort)

对一个整数列表做升序冒泡排序，返回一个新的已排序列表，
不修改原列表。

运行方法：
    python3 day-06/bubble_sort.py
"""


def bubble_sort(items: list[int]) -> list[int]:
    """冒泡排序：每轮把当前最大的数“冒泡”到末尾。"""
    result = list(items)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    nums = [5, 2, 9, 1, 7, 3]
    print(f"before: {nums}")
    print(f"after:  {bubble_sort(nums)}")

    # 自测
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([4, 4, 1, 4]) == [1, 4, 4, 4]
    assert bubble_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    original = [5, 2, 9, 1, 7, 3]
    assert bubble_sort(original) == [1, 2, 3, 5, 7, 9]
    assert original == [5, 2, 9, 1, 7, 3]  # 原列表不被修改
    print("All tests passed!")
