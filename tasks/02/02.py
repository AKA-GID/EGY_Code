from itertools import permutations, product

# Столбцы до F. Пропуски оставляем как None.
rows = [(None, 0, 1, 0), (0, None, None, 0), (None, 1, 1, None)]
zeros = []
for x, y, z, w in product(range(2), repeat=4):
    f = ((x == (not y)) <= (not (w <= x))) or not z
    if not f:
        zeros.append(dict(x=x, y=y, z=z, w=w))

# Перебираем и порядок столбцов, и различные строки для фрагмента.
for columns in permutations('xyzw'):
    for sample in permutations(zeros, len(rows)):
        if all(v is None or v == record[col]
               for row, record in zip(rows, sample)
               for col, v in zip(columns, row)):
            print(''.join(columns))
            break
