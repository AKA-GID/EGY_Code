from pathlib import Path

path = Path(__file__).with_name('demo_17.txt')
a = list(map(int, path.read_text(encoding='utf-8-sig').split()))

res = []
m = min(a)  # минимум всей последовательности
d = 33  # делитель из условия

for i in range(len(a) - 1):  # перебор соседних пар
    # or — хотя бы одно число, and — оба числа
    if a[i] % d == m or a[i+1] % d == m:
        res.append(a[i] + a[i+1])  # сохраняем сумму пары

print(len(res), max(res))  # для наименьшей суммы замени max на min
