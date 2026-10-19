from repair_cart import calculate_total_price, update_repair_price, remove_repair_item

def check_test_result(actual_value, expected_value, test_name):
    if actual_value == expected_value:
        print(test_name, "測試成功")
    else:
        print(test_name, "測試失敗：預期", expected_value, "實際", actual_value)

test_repair_cart = [
    {"item_name": "輪胎",
     "price": 1000},
    {"item_name": "煞車皮",
     "price": 600}
]
total_price_test_name = "計算總價"
actual_total_price = calculate_total_price(test_repair_cart)
expected_total_price = 1600
check_test_result(actual_total_price, expected_total_price, total_price_test_name)

update_test_cart = [
    {"item_name": "輪胎",
     "price": 1000},
    {"item_name": "煞車皮",
     "price": 600}
]
update_price_test_name = "修改價格"
update_repair_price(update_test_cart, 2, 750)
actual_updated_price = update_test_cart[1]["price"]
expected_updated_price = 750
check_test_result(actual_updated_price, expected_updated_price, update_price_test_name)

remove_test_cart = [
    {"item_name": "輪胎",
     "price": 1000},
    {"item_name": "煞車皮",
     "price": 600}
]
remove_item_test_name = "刪除項目"
remove_repair_item(remove_test_cart, 1)
actual_remaining_item_name = remove_test_cart[0]["item_name"]
expected_remaining_item_name = "煞車皮"
check_test_result(
    actual_remaining_item_name,
    expected_remaining_item_name,
    remove_item_test_name
)

empty_cart = []
empty_cart_test_name = "空的測試購物車"
actual_price = calculate_total_price(empty_cart)
expected_price = 0
check_test_result(actual_price, expected_price, empty_cart_test_name)
