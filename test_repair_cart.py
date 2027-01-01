import pytest
from repair_cart import calculate_total_price, update_repair_price, remove_repair_item

def test_calculate_total_price():
    test_repair_cart = [
        {"item_name": "輪胎",
         "price": 1000},
        {"item_name": "煞車皮",
         "price": 600}
    ]
    total_price_test_name = "計算總價"
    actual_total_price = calculate_total_price(test_repair_cart)
    expected_total_price = 1600
    assert actual_total_price == expected_total_price

def test_update_repair_price():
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
    assert actual_updated_price == expected_updated_price
def test_remove_repair_item():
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
    assert actual_remaining_item_name == expected_remaining_item_name
def test_empty_cart_total_price():
    empty_cart = []
    empty_cart_test_name = "空的測試購物車"
    actual_price = calculate_total_price(empty_cart)
    expected_price = 0
    assert actual_price == expected_price

def test_total_price_with_free_item():
    review = [
        {"item_name": "機油",
         "price": 450},
        {"item_name": "免費檢查",
         "price": 0}
    ]
    actual_price_review = calculate_total_price(review)
    expected_price_review = 450
    assert actual_price_review == expected_price_review

def test_update_price_rejects_zero_index():
    test_repair_cart = [
        {"item_name": "輪胎",
         "price": 1000},
        {"item_name": "煞車皮",
        "price": 600}
    ]
    with pytest.raises(ValueError):
        update_repair_price(test_repair_cart, 0, 750)
    assert test_repair_cart[1]["price"] == 600

def test_update_price_rejects_negative_price():
    test_repair_cart = [
        {"item_name": "輪胎",
        "price": 1000},
        {"item_name": "煞車皮",
        "price": 600}
    ]

    with pytest.raises(ValueError):
        update_repair_price(test_repair_cart, 1, -1)
    assert test_repair_cart[0]["price"] == 1000

def test_remove_item_rejects_zero_index():
    test_repair_cart = [
        {"item_name": "輪胎",
        "price": 1000},
        {"item_name": "煞車皮",
        "price": 600}
    ]

    with pytest.raises(ValueError):
        remove_repair_item(test_repair_cart, 0)
    assert len(test_repair_cart) == 2

def test_update_price_rejects_too_large_index():
    test_repair_cart = [
        {"item_name": "輪胎",
        "price": 1000},
        {"item_name": "煞車皮",
        "price": 600}
    ]

    with pytest.raises(ValueError):
        update_repair_price(test_repair_cart, 3, 0)
    assert test_repair_cart == [
        {"item_name": "輪胎",
        "price": 1000},
        {"item_name": "煞車皮",
        "price": 600}
    ]

def test_remove_item_rejects_too_large_index():
    test_repair_cart = [
    {"item_name": "輪胎",
    "price": 1000},
    {"item_name": "煞車皮",
    "price": 600}
    ]

    with pytest.raises(ValueError):
        remove_repair_item(test_repair_cart, 3)
    assert len(test_repair_cart) == 2
