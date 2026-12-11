import bisect


def lis_binary_search(nums):
    end_deck = []
    for num in nums:
        idx = bisect.bisect_left(end_deck, num)
        if idx == len(end_deck):
            end_deck.append(num)
        else:
            end_deck[idx] = num

    return len(end_deck)
