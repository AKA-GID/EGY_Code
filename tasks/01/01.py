from itertools import permutations

# Дороги на схеме и ненулевые клетки над диагональю таблицы.
edges = 'FC FA FD CB DB DE BE AE'.split()
roads = {(1, 2): 39, (1, 5): 53, (1, 6): 30, (2, 3): 21,
         (3, 4): 8, (3, 5): 3, (4, 5): 13, (4, 6): 5}

answers = set()
for order in permutations(range(1, 7)):
    number = dict(zip('ABCDEF', order))

    def road(edge):
        a, b = edge
        return tuple(sorted((number[a], number[b])))

    if {road(e) for e in edges} == set(roads):
        answers.add(roads[road('EA')] + roads[road('BC')])

print(*sorted(answers))
