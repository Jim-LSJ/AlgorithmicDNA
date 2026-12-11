import math


def stock_at_most_k_transactions(prices: list[int], k: int) -> int:
    no_stock = [0] * (k + 1)
    have_stock = [-math.inf] * (k + 1)

    for price in prices:
        for t in range(1, k + 1):
            have_stock[t] = max(have_stock[t], no_stock[t - 1] - price)
            no_stock[t] = max(no_stock[t], have_stock[t] + price)

    return no_stock[k]
