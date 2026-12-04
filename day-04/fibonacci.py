"""Day 4: 斐波那契数列 (Fibonacci sequence)

返回第 n 个斐波那契数（从 F(0) = 0, F(1) = 1 开始），
并生成数列的前 n 项。

运行方法：
    python3 day-04/fibonacci.py
"""


def fibonacci(n: int) -> int:
    """返回第 n 个斐波那契数，n 必须是非负整数。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_list(count: int) -> list[int]:
    """返回斐波那契数列的前 count 项。"""
    if count < 0:
        raise ValueError("count must be non-negative")
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    for n in [0, 1, 2, 5, 10, 20]:
        print(f"F({n}) = {fibonacci(n)}")
    print(f"first 10: {fibonacci_list(10)}")

    # 自测
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert fibonacci_list(0) == []
    assert fibonacci_list(1) == [0]
    assert fibonacci_list(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    try:
        fibonacci(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("fibonacci(-1) should raise ValueError")
    print("All tests passed!")
