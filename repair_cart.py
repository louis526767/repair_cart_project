def calculate_total_price(repair_cart):
    total_price = 0
    for repair_item in repair_cart:
        total_price += repair_item["price"]

    return total_price

def update_repair_price(repair_cart, update_choice, new_price):
    if not len(repair_cart) >= update_choice >= 1:
        raise ValueError("請輸入正確編號")
    elif new_price < 0:
        raise ValueError("請輸入正確價格")
    else:
        repair_cart[update_choice - 1]["price"] = new_price

def remove_repair_item(repair_cart, remove_choice):
    if not len(repair_cart) >= remove_choice >= 1:
        raise ValueError("請輸入正確編號")
    else:
        repair_cart.pop(remove_choice - 1)

def main():

    repair_cart = [
        {"item_name": "輪胎",
        "price": 1000},
        {"item_name": "煞車皮",
        "price": 600},
        {"item_name": "機油",
        "price": 450}
    ]
    new_item_name = input("請輸入維修項目")
    while True:
        try:
            new_item_price = int(input("請輸入維修價格"))
        except ValueError:
            print("請輸入數字")
            continue

        if new_item_price < 0:
            print("價格不能小於0")
            continue
        break

    new_repair_item = {
        "item_name": new_item_name,
        "price": new_item_price
    }

    repair_cart.append(new_repair_item)

    for index, repair_item in enumerate(repair_cart, start=1):
        print(
            index,
            repair_item["item_name"],
            repair_item["price"]
        )
    while True:
        try:
            update_choice = int(input("請輸入要修改的編號："))
        except ValueError:
            print("請輸入數字")
            continue

        if 1 <= update_choice <= len(repair_cart):
            break
        else:
            print("修改失敗：請輸入正確編號")
            continue

    while True:
        try:
            new_price = int(input("請輸入新的價格"))
        except ValueError:
            print("請輸入數字")
            continue

        if new_price < 0:
            print("價格不能小於0")
            continue
        else:
            update_repair_price(repair_cart, update_choice, new_price)
            break

    while True:
        try:
            remove_choice = int(input("請輸入要刪除的編號"))
        except ValueError:
            print("請輸入數字")
            continue

        if 1 <= remove_choice <= len(repair_cart):
            remove_repair_item(repair_cart, remove_choice)
            break
        else:
            print("刪除失敗：請輸入正確編號")

    for repair_item in repair_cart:
        print(
            repair_item["item_name"],
            repair_item["price"]
        )
    total_price = calculate_total_price(repair_cart)
    print("總價：", total_price)

if __name__ == "__main__":
    main()
