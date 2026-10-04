a=float(input('Первое число:'))
b=float(input('Второе число:'))
operator=input('Введите оператор:')
if operator == '+':
    res=a+b
    print(f'{res:.2f}')
elif operator == '-':
    res=a-b
    print(f'{res:.2f}')
elif operator == '*':
    res=a*b
    print(f'{res:.2f}')
elif operator == '/':
    if b==0:
        print('Деление на ноль запрещено')
    else:
        res=a/b
        print(f'{res:.2f}')
else:
    print('Неизвестная ошибка')

