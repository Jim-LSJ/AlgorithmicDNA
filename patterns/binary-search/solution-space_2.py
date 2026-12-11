def max_feasible_answer(low: int, high: int, is_feasible) -> int:
    # Find the maximum mid in [low, high] where is_feasible(mid) is True
    left, right = low, high + 1
    while left < right:
        mid = left + (right - left) // 2
        if is_feasible(mid):
            left = mid + 1
        else:
            right = mid
    return left - 1
