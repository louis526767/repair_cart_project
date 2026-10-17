from repair_cart import calculate_total_price, update_repair_price, remove_repair_item

test_repair_cart = [
    { "item_name": "輪胎",
        "price": 1000},
    {"item_name": "煞車皮",
    "price": 600}
]
actual_total_price = calculate_total_price(test_repair_cart)
expected_total_price = 1600
if actual_total_price == expected_total_price:
    print("測試成功")
else:
    print("測試失敗")

update_test_cart = [
    { "item_name": "輪胎",
        "price": 1000},
    {"item_name": "煞車皮",
    "price": 600}
]
update_repair_price(update_test_cart, 2, 750)
actual_updated_price = update_test_cart[1]["price"]
expected_updated_price = 750
if actual_updated_price == expected_updated_price:
    print("測試成功")
else:
    print("測試失敗")

remove_test_cart = [
    { "item_name": "輪胎",
        "price": 1000},
    {"item_name": "煞車皮",
    "price": 600}
]
remove_repair_item(remove_test_cart, 1)
actual_remaining_item_name = remove_test_cart[0]["item_name"]
expected_remaining_item_name = "煞車皮"
if actual_remaining_item_name == expected_remaining_item_name:
    print("測試成功")
else:
    print("測試失敗")
