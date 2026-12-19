from turtle import *
k=10
screensize(1200,1900)
tracer(0)
left(90)#изначально выставляем черепашку вверх т.к она стоит лицом к правой границе экрана
for x in range(6):# mут можно менять код по условию задачи, но не трогать остальное
    fd(24*k)
    rt(90)
    fd(30*k)
    rt(90)
penup()#поднимаем хвост, чтоб перейти ко второй фигуре
fd(2*k)
rt(90)
fd(10*k)
lt(90)
pendown()#чтоб рисовать опускаем хвост
for i in range(6):
    fd(75*k)
    rt(90)
    fd(71*k)
    rt(90)
penup()
for x in range(-10,35):#тут уже код нельзя менять
    for y in range(-10,30):
        goto(x*k,y*k)
        dot(3,'red')
update()
done()