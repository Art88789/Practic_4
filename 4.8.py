print('Как зовут?')
x= input()
print(f'Приятно,{x}. Меня Марк')
print('Сколько лет?')
y=int(input())
if y>78:
    print(f'Вы старше на {y-78}')
else:
    print(f'Я вас старше на {78-y}')
print('вам нравится прогать?')
u = input()
if u=='нет':
    print('Жаль')
elif u=='да':
    print('Ураа')
