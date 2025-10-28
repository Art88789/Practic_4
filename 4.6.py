x = input('Введите счет через ":" ')
y,u = x.split(':')
y1 = int(y)
u1 = int(u)
if y1>u1:
    print('1 команда')
elif y1<u1:
    print('2 команда')
else:
    print(0)
