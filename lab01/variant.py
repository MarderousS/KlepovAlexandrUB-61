order_name = input("Введите название заказа: ")
customer_name = input("Введите имя заказчика: ")
item1_name = input("Введите название первой позиции: ")
item1_qty = int(input("Введите количество первой позиции: "))
item1_price = float(input("Введите цену за единицу первой позиции: "))
item2_name = input("Введите название второй позиции: ")
item2_qty = int(input("Введите количество второй позиции: "))
item2_price = float(input("Введите цену за единицу второй позиции: "))
delivery_cost = float(input("Введите стоимость доставки: "))
paid_amount = float(input("Введите внесённую сумму: "))
item1_cost = item1_qty * item1_price
item2_cost = item2_qty * item2_price
goods_total = item1_cost + item2_cost
total_with_delivery = goods_total + delivery_cost
total_quantity = item1_qty + item2_qty
change = paid_amount - total_with_delivery
print("\n" + "=" * 40)
print(f"Заказ: {order_name}")
print(f"Заказчик: {customer_name}")
print("-" * 40)
print(f"{item1_name} | {item1_qty} | {item1_price:.2f} | {item1_cost:.2f}")
print(f"{item2_name} | {item2_qty} | {item2_price:.2f} | {item2_cost:.2f}")
print("-" * 40)
print(f"Общее количество единиц: {total_quantity}")
print(f"Стоимость товаров без доставки: {goods_total:.2f}")
print(f"Стоимость доставки: {delivery_cost:.2f}")
print(f"Общая сумма с доставкой: {total_with_delivery:.2f}")
print(f"Внесённая сумма: {paid_amount:.2f}")
print(f"Сдача: {change:.2f}")
print("=" * 40)
