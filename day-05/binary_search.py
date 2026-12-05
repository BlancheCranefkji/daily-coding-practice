"""Day 5: 二分查找 (binary search)

在一个已排序的升序列表中查找目标值，返回其下标；
找不到返回 -1。

运行方法：
    python3 day-05/binary_search.py
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """在升序列表中用二分查找 target，返回下标，找不到返回 -1。"""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11, 13]
    for target in [1, 7, 13, 4, 0, 20]:
        print(f"{target}: {binary_search(nums, target)}")

    # 自测
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 13) == 6
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 0) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 20) == -1
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 6) == -1
    print("All tests passed!")
