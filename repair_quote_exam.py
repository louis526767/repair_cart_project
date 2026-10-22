# repair_cart = [
#     {"item_name": "輪胎", "price": 1000},
#     {"item_name": "煞車皮", "price": 600},
#     {"item_name": "機油", "price": 450},
#     {"item_name": "機油", "price": 650}
# ]

# while True:
#     search_name = input("請輸入要搜尋的維修項目：").strip()
#     if search_name == "":
#         print("請重新輸入，內容不得為空白")
#         continue
#     break
# found = False
# for repair_item in repair_cart:
#     if search_name in repair_item["item_name"]:
#         found = True
#         print(repair_item["item_name"], repair_item["price"])
# if found == False:
#     print("找不到項目")



# def culculate_total_price(repair_cart):
#     total_price = 0
#     for item_price in repair_cart:
#         total_price += item_price["price"]
#     return total_price

repair_cart = [
    {
        "item_name": "輪胎",
        "price": 1000
    },
    {
        "item_name": "煞車皮",
        "price": 600
    },
    {
        "item_name": "機油",
        "price": 450
    },
    {
        "item_name": "免費檢查",
        "price": 0
    }
]

# new_item_name = input("請輸入維修項目")
# while True:
#     try:
#         new_repair_price = int(input("請輸入維修價格"))
#         if new_repair_price >= 0:
#             repair_cart.append({
#                 "item_name": new_item_name,
#                 "price": new_repair_price
#             })
#             break
#         else:
#             print("請輸入大於0或等於0的數字")
#             continue
#     except ValueError:
#         print("請輸入數字")

# for index, list_item in enumerate(repair_cart, start=1):
#     print(index, list_item["item_name"], list_item["price"])

# while True:
#     try:
#         change_choice = int(input("請輸入要修改的編號"))
#         if change_choice < 1 or change_choice > len(repair_cart):
#             print("請輸入正確編號")
#         else:
#             while True:
#                 try:
#                     change_price = int(input("請輸入要修改的價格"))
#                     if change_price < 0:
#                         print("請輸入大於0或等於0的數字")
#                     else:
#                         repair_cart[change_choice - 1]["price"] = change_price
#                         break
#                 except ValueError:
#                     print("請輸入數字")
#                     continue
#             break
#     except ValueError:
#         print("請輸入數字")

# while True:
#     try:
#         delete_choice = int(input("請輸入要刪除的編號"))
#         if delete_choice < 1 or delete_choice > len(repair_cart):
#             print("請輸入正確編號")
#         else:
#             repair_cart.pop(delete_choice - 1)
#             break
#     except ValueError:
#         print("請輸入數字")

# for index, list_item in enumerate(repair_cart, start=1):
#     print(index, list_item["item_name"], list_item["price"])

# total_repair_cart_price = culculate_total_price(repair_cart)
# print("總金額：", total_repair_cart_price)

prices = [600, 450, 1000]
sorted_prices = sorted(prices, reverse=True)
print(sorted_prices)
print(prices)


def get_repair_price(repair_item):
    return repair_item["price"]

sorted_cart = sorted(repair_cart, key=get_repair_price, reverse=False)
for repair_item in sorted_cart:
    print(repair_item["item_name"], repair_item["price"])
