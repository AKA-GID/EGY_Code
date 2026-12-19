from pathlib import Path

path = Path(__file__).with_name('demo_24.txt')
f = path.open(encoding='utf-8-sig')
s = f.read().strip()
f.close()

kmax = 0
start = 0  # начало текущего выражения
num = 0  # начало текущего числа
for i in range(len(s)):
    if s[i] in '-*':  # знаки из задания
        if i == num:  # знак в начале или два знака подряд
            start = i + 1
        num = i + 1
    else:
        if i > num and s[num] == '0':  # 0 допустим, а 06 уже нет
            start = i
            num = i
        k = i - start + 1
        kmax = max(kmax, k)  # выражение заканчивается цифрой

print(kmax)
