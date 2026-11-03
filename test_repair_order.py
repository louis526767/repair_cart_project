import pytest
from repair_tools.repair_order import RepairOrder

def test_repair_order_initial_state():
    order = RepairOrder("R001", "ABC-123")
    assert order.status == "處理中"
    assert order.items == []
    assert order.order_id == "R001"
    assert order.plate == "ABC-123"

def test_repair_order_complete():
    order = RepairOrder("R002", "ABC-456")
    order.complete()
    assert order.status == "已完成"

def test_repair_order_add_items():
    order = RepairOrder("R003", "ABC-789")
    order.add_item("機油", 450)
    order.add_item("空氣濾芯", 350)
    assert order.items == [{"item_name": "機油", "price": 450}, {"item_name": "空氣濾芯", "price": 350}]

def test_repair_order_calculate_total():
    order = RepairOrder("R004", "ABC-789")
    order.add_item("機油", 450)
    order.add_item("空氣濾芯", 350)
    total_price = order.calculate_total()
    assert total_price == 800

def test_repair_order_total_with_no_items():
    order = RepairOrder("R005", "ABC-234")
    total_price = order.calculate_total()
    assert total_price == 0

def test_repair_order_items_are_independent():
    first_order = RepairOrder("R006", "ABC-567")
    second_order = RepairOrder("R007", "ABC-891")
    first_order.add_item("機油", 450)
    assert second_order.items == []
    assert first_order.items == [{"item_name": "機油", "price": 450}]

def test_repair_order_rejects_negative_price():
    order = RepairOrder("R008", "ABC-912")
    with pytest.raises(ValueError):
        order.add_item("機油", -100)
    assert order.items == []

def test_repair_order_accepts_zero_price():
    order = RepairOrder("R009", "ABC-123")
    order.add_item("免費檢查", 0)
    assert order.items == [{"item_name": "免費檢查", "price": 0}]

def test_illegal_item_and_keep_old_item():
    order = RepairOrder("R10", "ABC-123")
    order.add_item("機油", 450)
    with pytest.raises(ValueError):
        order.add_item("輪胎", -100)
    assert order.items == [{"item_name": "機油", "price": 450}]
