total_volume = int(input("Количество студентов: "))
capacity = int(input("Мест в автобусе: "))
fully_filled_units = total_volume // capacity
remainder = total_volume % capacity
min_units = (total_volume + capacity - 1) // capacity
print(f"Количество заполненных единиц: {fully_filled_units}")
print(f"Остаток: {remainder}")
print(f"Минимальное число единиц для размещения всего объёма: {min_units}")
