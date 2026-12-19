from pathlib import Path

# R — стена справа, D — снизу, RD — обе. Пример клетки: 15R.
path = Path(__file__).with_name('demo_18.txt')
field = [line.split() for line in path.read_text().splitlines()]
n = len(field)

def score(choose):
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            cell = field[i][j]
            moves = []
            if j + 1 < n and 'R' not in cell:
                moves.append(dp[i][j + 1])
            if i + 1 < n and 'D' not in cell:
                moves.append(dp[i + 1][j])
            dp[i][j] = int(cell.rstrip('RD')) + choose(moves, default=0)
    return dp[0][0]

print(score(max), score(min))
