zar=int(input('Введите заряд:'))
if zar>100 or zar<0:
    print('Ошибка диапазона')
elif 0<=zar<20:
    print('Низкий')
elif 20<=zar<80:
    print('Средний')
else:
    print('Высокий')
