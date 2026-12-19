from math import isqrt

def first_divisor(n):
    if n % 2 == 0:
        return 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return d
    return n  # при n >= 2 это значит, что n простое

n = 1103285717
found = 0
while found < 5:
    n += 1
    p = first_divisor(n)
    if p == n or str(p).count('16') != 1:
        continue
    q = n // p
    if str(q).count('16') == 1 and first_divisor(q) == q:
        print(n, p)
        found += 1
