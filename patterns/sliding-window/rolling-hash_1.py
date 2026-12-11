from collections import Counter


def has_unique_subarray(nums, k):
    base = 131313     # better to be a prime
    mod = 10**9 + 7   # must be a prime
    power = pow(base, k - 1, mod)

    # initialize the hash value for the first subarray
    h = 0
    for i in range(k):
        h = (h * base + nums[i]) % mod  # shift, add right

    counts = Counter()
    counts[h] = 1
    for i in range(k, len(nums)):
        h = ((h - nums[i - k] * power) * base + nums[i]) % mod  # remove left, shift, add right
        counts[h] += 1

    return any(c == 1 for c in counts.values())
