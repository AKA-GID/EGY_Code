from pathlib import Path

totals = {}
copies = []
used = 0
path = Path(__file__).with_name('demo_26.txt')
with path.open(encoding='utf-8-sig') as f:
    n, k = map(int, f.readline().split())
    for line in f:
        time, client, size = line.split()
        size = int(size)
        totals[client] = totals.get(client, 0) + size

        if used + size > k:
            if time < '12:00:00':
                copies.append(used)
            used = 0
        used += size

leader = max(totals, key=totals.get)
copies.sort()
print(leader, sum(copies[-2:]))
