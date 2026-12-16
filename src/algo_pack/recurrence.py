def check(a: object) -> bool:
    if not isinstance(a, int) or isinstance(a, bool):
        return False
    return True

def gcd_iterative(a: int, b: int) -> int:
    if not check(a) or not check(b):
        raise TypeError("Аргументы должны быть целыми числами.")
    if a == b == 0:
        return 0
    while b != 0:
        a, b = b, a % b
    return abs(a)

def gcd_recursive(a: int, b: int) -> int:
    if not check(a) or not check(b):
        raise TypeError
    if a == b == 0:
        return 0
    if b != 0:
        return gcd_recursive(b, a % b)
    return abs(a)