from itertools import product

letters = 'АЕКНТЦ'  # именно в порядке из условия
length = 5

for k, word in enumerate(product(letters, repeat=length), start=1):
    s = ''.join(word)
    if k % 2 == 0 and s[0] not in 'АЕК' and 'Т' in s:
        print(k)
        # Для проверки слова раскомментируй следующую строку.
        # print(s)
        break
