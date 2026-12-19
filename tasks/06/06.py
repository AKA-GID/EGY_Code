# Прямоугольники заданы границами x и y, обе границы включены.
def overlap(a, b, c, d):
    return max(0, min(b, d) - max(a, c) + 1)

width = overlap(0, 30, 10, 10 + 71)
height = overlap(0, 24, 2, 2 + 75)
print(width * height)
