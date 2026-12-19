from pathlib import Path
from functools import lru_cache

path = Path(__file__).with_name('demo_22.txt')

t = 7  # на какой миллисекунде считаем процессы
a = {}
for s in path.read_text(encoding='utf-8-sig').splitlines():
    i, time, dep = s.split(maxsplit=2)  # номер, длительность, зависимости
    a[int(i)] = (int(time), list(map(int, dep.split(';'))))

@lru_cache(None)
def F(i):
    if i == 0: return 0  # независимый процесс начинает на 1-й мс
    time, dep = a[i]
    return max(F(j) for j in dep) + time  # последняя мс процесса

k = 0
for i in a:
    start = F(i) - a[i][0] + 1
    if start <= t <= F(i):
        k += 1
print(k)
