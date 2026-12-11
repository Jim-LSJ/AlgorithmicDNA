def gcd(a, b) -> int:
    return a if b == 0 else gcd(b, a % b)


def lcm(a, b) -> int:
    return a * b // gcd(a, b)
