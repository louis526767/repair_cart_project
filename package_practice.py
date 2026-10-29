from repair_tools.price_tools import calculate_item_total
from repair_tools.motorcycle import Motorcycle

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
