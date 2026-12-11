def min_feasible_answer(low: int, high: int, is_feasible) -> int:
    # Find the minimum mid in [low, high] where is_feasible(mid) is True
    left, right = low, high + 1
    while left < right:
        mid = left + (right - left) // 2
        if is_feasible(mid):
            right = mid
        else:
            left = mid + 1
    return left
