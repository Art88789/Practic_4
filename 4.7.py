x = input()
y,y1,y2 = x.split(' ')
u=int(y)
u1 = int(y1)
u2 = int(y2)
if u>u1 and u>u2:
    print(u)
elif u1>u2:
    print(u1)
else:
    print(u2)
