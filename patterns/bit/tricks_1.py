def xor_single(nums: list[int]) -> int:
    res = 0
    for x in nums:
        res ^= x
    return res


def lowbit(x: int) -> int:
    return x & -x
