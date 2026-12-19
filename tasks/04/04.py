from itertools import product

known = {'Б': '00', 'Н': '010', 'Л': '111'}
word = 'КОЛОБОК'
# В этой задаче обе буквы помещаются в свободные ветви до глубины 3.
codes = [''.join(bits) for n in range(1, 4) for bits in product('01', repeat=n)]
lengths = []
for k, o in product(codes, repeat=2):
    table = {**known, 'К': k, 'О': o}
    if any(table[a].startswith(table[b]) for a in table for b in table if a != b):
        continue
    lengths.append(sum(len(table[ch]) for ch in word))
print(min(lengths))
