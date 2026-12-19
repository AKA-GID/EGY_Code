from turtle import *

# Масштаб и смещение нужны только для отображения на экране.
k = 7
setup(760, 700)
tracer(0)
penup()
goto(-290, -280)
left(90)
pendown()

for _ in range(6):
    forward(24 * k)
    right(90)
    forward(30 * k)
    right(90)

penup()
forward(2 * k)
right(90)
forward(10 * k)
left(90)
pendown()
pencolor('blue')
for _ in range(6):
    forward(75 * k)
    right(90)
    forward(71 * k)
    right(90)

penup()
hideturtle()
for x in range(31):
    for y in range(25):
        goto(x * k - 290, y * k - 280)
        dot(3, 'red' if x >= 10 and y >= 2 else 'gray')
update()
done()
