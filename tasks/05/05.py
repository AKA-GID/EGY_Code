limit = 95  # R должно быть строго больше этого числа
best = None
n = 1
# Справа всегда добавляются две цифры, поэтому R >= 4 * n.
while best is None or 4 * n < best:
    s = bin(n)[2:]
    if n % 2 == 0:
        s = '11' + s + '11'
    else:
        s = '1' + s + '00'
    r = int(s, 2)
    if r > limit and (best is None or r < best):
        best = r
    n += 1

print(best)
