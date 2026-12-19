from pathlib import Path

path = Path(__file__).with_name('demo_9.txt')
f = path.open(encoding='utf-8-sig')  # меняй имя, если файл называется иначе
k = 0
for s in f:
    a = list(map(int, s.split()))  # читаем числа из строки
    p = [x for x in a if a.count(x) > 1]  # повторяющиеся
    n = [x for x in a if a.count(x) == 1]  # встречаются один раз

    # Меняй условия здесь. Для пяти разных чисел повторов нет.
    if len(p) == 0 and len(n) == 5:
        # Из общей суммы вычитаем минимум и максимум, остаются три числа.
        if 2 * (max(a) + min(a)) > sum(a) - max(a) - min(a):
            k += 1
f.close()
print(k)
