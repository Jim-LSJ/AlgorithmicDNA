from collections import Counter
from functools import lru_cache


def interval_split_dp(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    @lru_cache(None)
    def dp(i1: int, i2: int, length: int) -> bool:
        if s1[i1 : i1 + length] == s2[i2 : i2 + length]:
            return True
        if Counter(s1[i1 : i1 + length]) != Counter(s2[i2 : i2 + length]):
            return False

        for k in range(1, length):
            if dp(i1, i2, k) and dp(i1 + k, i2 + k, length - k):
                return True
            if dp(i1, i2 + length - k, k) and dp(i1 + k, i2, length - k):
                return True
        return False

    return dp(0, 0, len(s1))
