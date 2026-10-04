price=int(input('Цена одной тетради в рублях:'))
count=int(input('Количество тетрадей:'))
paid=int(input('Переданная сумма:'))
if paid>=price*count:
    st=price*count
    sd=paid-st
print(f'Стоимость покупки:{st},Сдача:{sd}')
