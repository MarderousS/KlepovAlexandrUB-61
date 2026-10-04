rejected_count=0
number = int(input("Введите целое число: "))
while number <= 0:
    rejected_count += 1
    number = int(input("Введите целое число (нужно положительное): "))
print(f"Квадрат числа: {number ** 2}")
print(f"Количество отклоненных попыток: {rejected_count}")
