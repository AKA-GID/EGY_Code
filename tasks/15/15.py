def D(n, m):
    if n % m == 0:
        return True
    else:
        return False

# Для такого же условия меняй только границы отрезка и делитель.
a, b = 70, 90
m = 22

for A in range(b, 0, -1):  # ищем наибольшее A, идём от большего к меньшему
    k = 0
    for x in range(1, b + 1):  # при x > b импликация всегда истинна
        if D(x, A) or ((a <= x <= b) <= (not D(x, m))):
            k += 1
    if k == b:  # формула истинна для всех проверенных x
        print(A)
        break
