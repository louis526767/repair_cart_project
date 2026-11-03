class RepairOrder:
    def __init__(self, order_id, plate):
        self.order_id = order_id
        self.plate = plate
        self.status = "處理中"
        self.items = []

    def complete(self):
        self.status = "已完成"

    def add_item(self, item_name, price):
        if price < 0:
            raise ValueError("價格不能為負數")
        else:
            self.items.append({"item_name": item_name, "price": price})

    def calculate_total(self):
        total_price = 0
        for item in self.items:
            total_price += item["price"]
        return total_price
