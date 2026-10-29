class RepairOrder:
    def __init__(self, order_id, plate):
        self.order_id = order_id
        self.plate = plate
        self.status = "處理中"

    def complete(self):
	    self.status = "已完成"
