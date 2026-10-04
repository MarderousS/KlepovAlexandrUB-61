n = int(input("Введите n: "))
count = 0
total_sum = 0
for _ in range(n):
    num = int(input())
    if num %2 == 0:  
        count += 1
        total_sum += num
print(f"Количество: {count}")
print(f"Сумма: {total_sum}")


