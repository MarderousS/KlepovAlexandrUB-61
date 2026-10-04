n = int(input("Введите n: "))
first_num = int(input())
total_sum = first_num
positive_count = 1 if first_num > 0 else 0
max_value = first_num
for x in range(n - 1):
    num = int(input())
    total_sum += num
    if num > 0:
        positive_count += 1
    if num > max_value:
        max_value = num
print(f"Сумма: {total_sum}")
print(f"Количество положительных значений: {positive_count}")
print(f"Максимум: {max_value}")
