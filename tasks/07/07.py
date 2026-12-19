from math import ceil

seconds = 2 * 60 + 27
frequency = 32000
depth = 16
channels = 2  # стерео
bits = frequency * depth * channels * seconds
print(ceil(bits / 8 / 1024))  # целых Кбайт должно хватить
