#простейший перебор(в скромном виде)

print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                if (((x==(not(y))) <= (not(w<=x))) or not(z))==0: #меняется эта часть по условию задачи
                    print(x,y,z,w)