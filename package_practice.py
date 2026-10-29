from repair_tools.price_tools import calculate_item_total
from repair_tools.motorcycle import Motorcycle
from repair_tools.repair_order import RepairOrder

price = calculate_item_total(350, 2)
print(price)

motorcycle = Motorcycle("LAN-9781", 50000)
second_motorcycle = Motorcycle("ABC-1234", 10000)
third_motorcycle = Motorcycle("DEF-5678", 20000)
motorcycle.update_mileage(51000)
third_motorcycle.update_mileage(20500)

print(motorcycle.plate, motorcycle.mileage)
print(second_motorcycle.plate, second_motorcycle.mileage)
print(third_motorcycle.plate, third_motorcycle.mileage)


first_order = RepairOrder("R001", "ABC-123")
second_order = RepairOrder("R002", "ABC-456")
second_order.complete()
print(first_order.status)
print(second_order.status)

first_order.add_item("機油", 450)
first_order.add_item("空氣濾芯", 350)
print(first_order.items)
print(second_order.items)

first_order_price = first_order.calculate_total()
print(first_order_price)
second_order_price = second_order.calculate_total()
print(second_order_price)
