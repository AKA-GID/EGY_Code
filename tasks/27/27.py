from itertools import combinations
from math import dist
from pathlib import Path

particles = []
path = Path(__file__).with_name('demo_27.txt')
with path.open(encoding='utf-8-sig') as f:
    for line in f:
        *values, tag = line.replace(',', '.').split()
        x, y, vx, vy, m = map(float, values)
        energy = m * (vx**2 + vy**2) / 2
        particles.append((energy, x, y, tag))

particles.sort()  # энергия стоит на первом месте
groups = []
for particle in particles:
    if not groups or particle[0] - groups[-1][0][0] > 2:
        groups.append([])
    groups[-1].append(particle)

q1 = q2 = 0
for group in groups:
    center = group[len(group) // 2]
    q2 = max(q2, center[0])
    points = [(x, y) for e, x, y, tag in group if tag == 'II']
    for a, b in combinations(points, 2):
        q1 = max(q1, dist(a, b))

print(int(q1 * 10000), int(q2 * 10000))
