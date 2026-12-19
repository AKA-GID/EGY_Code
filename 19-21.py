# Две кучи. Для похожей игры меняй параметры и четыре хода в F.
start = 17
limit = 133
add = 4
mul = 2

# p — номер следующего хода. Петя ходит при p=1,3, Ваня при p=2,4.
# wins — значения p ПОСЛЕ победного хода. Например, (3,) для первого хода Вани.
def F(x, y, p, wins, possible=False):
    if x + y >= limit:
        return p in wins
    if p == max(wins):
        return False

    moves = [F(x+add, y, p+1, wins, possible),
             F(x*mul, y, p+1, wins, possible),
             F(x, y+add, p+1, wins, possible),
             F(x, y*mul, p+1, wins, possible)]

    # В №19 оба хода можно подобрать. В остальных задачах игрок
    # выбирает свой ход (any), а соперник может пойти как угодно (all).
    if possible or p % 2 != wins[0] % 2:
        return any(moves)
    return all(moves)


s_values = range(1, limit-start)  # здесь от 1 до 115 включительно

# 19. Возможна победа Вани первым ходом.
for s in s_values:
    if F(start, s, 1, (3,), True):
        print('19:', s)
        break

# 20. Петя выигрывает вторым ходом и не может первым.
res = []
for s in s_values:
    if not F(start, s, 1, (2,)) and F(start, s, 1, (4,)):
        res.append(s)
print('20:', *res[:2])  # два наименьших значения

# 21. Ваня гарантирует победу за два своих хода, но не за один.
for s in s_values:
    if F(start, s, 1, (3, 5)) and not F(start, s, 1, (3,)):
        print('21:', s)
        break

