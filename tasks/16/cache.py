from functools import lru_cache

@lru_cache(None)  # запоминаем уже вычисленные значения
def F(n):
    if n == 1:
        return 1
    elif n > 1:
        return n * F(n-1)

# Считаем по порядку, чтобы F(i-1) уже была в памяти.
# Правая граница range на 1 больше максимального аргумента.
for i in range(1, 3039):
    F(i)

print((F(3038) + 5 * F(3037)) // F(3036))
