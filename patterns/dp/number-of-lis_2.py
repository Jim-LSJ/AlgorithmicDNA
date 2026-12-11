from typing import Tuple


class BIT:
    def __init__(self, size):
        self.size = size
        self.lengths = [0] * (size + 1)
        self.counts = [0] * (size + 1)

    def update(self, i, length, count):
        while i <= self.size:
            if self.lengths[i] < length:
                self.lengths[i] = length
                self.counts[i] = count
            elif self.lengths[i] == length:
                self.counts[i] += count
            i += i & (-i)

    def query(self, i) -> Tuple[int, int]:
        max_len, count = 0, 0
        while i > 0:
            if self.lengths[i] > max_len:
                max_len = self.lengths[i]
                count = self.counts[i]
            elif self.lengths[i] == max_len:
                count += self.counts[i]
            i -= i & (-i)
        return max_len, count


def numberOfLIS(nums):
    sorted_nums = sorted(set(nums))
    index = {num: idx + 1 for idx, num in enumerate(sorted_nums)}
    bit = BIT(len(index))
    for num in nums:
        idx = index[num]
        max_len, count = bit.query(idx - 1)
        bit.update(idx, max_len + 1, max(count, 1))

    return bit.query(len(index))
