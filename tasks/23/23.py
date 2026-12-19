from pathlib import Path
from functools import lru_cache
from decimal import Decimal

path = Path(__file__).with_name('demo_23.txt')

start, end = 1, 100  # начальная и конечная вершины
a = {}
for s in path.read_text(encoding='utf-8-sig').splitlines():
    x, y, w = s.split()
    a.setdefault(int(x), []).append((int(y), Decimal(w.replace(',', '.'))))

@lru_cache(None)  # запоминаем кратчайший путь от каждой вершины
def F(x):
    if x == end: return 0
    m = Decimal('Infinity')  # из тупика до цели не добраться
    for y, w in a.get(x, []):
        m = min(m, w + F(y))
    return m

print(int(F(start)))  # берём целую часть только у итоговой суммы
