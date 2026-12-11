import math


def state_machine_stock(prices: list[int]) -> int:
    no_stock = 0
    have_stock = -math.inf

    for price in prices:
        prev_no_stock = no_stock
        no_stock = max(no_stock, have_stock + price)
        have_stock = max(have_stock, prev_no_stock - price)

    return no_stock
