# Меняй порог, начальные кучи и ходы по условию.
limit = 133
start = 17

# p — номер следующего хода. Ваня ходит на 2-м и 4-м ходу.
def F(x, y, p):
    if x + y >= limit: return p == 3 or p == 5
    if p == 5: return False

    if p % 2 == 1:  # Петя может выбрать любой ход
        return F(x+4,y,p+1) and F(x*2,y,p+1) and F(x,y+4,p+1) and F(x,y*2,p+1)
    else:  # Ване достаточно одного подходящего хода
        return F(x+4,y,p+1) or F(x*2,y,p+1) or F(x,y+4,p+1) or F(x,y*2,p+1)

# Проверяем отдельно, может ли Ваня гарантировать победу сразу.
def F1(x, y, p):
    if x + y >= limit: return p == 3
    if p == 3: return False

    if p % 2 == 1:
        return F1(x+4,y,p+1) and F1(x*2,y,p+1) and F1(x,y+4,p+1) and F1(x,y*2,p+1)
    else:
        return F1(x+4,y,p+1) or F1(x*2,y,p+1) or F1(x,y+4,p+1) or F1(x,y*2,p+1)

for s in range(1, limit-start):
    if F(start,s,1) and not F1(start,s,1):
        print(s)
        break  # минимальное S
