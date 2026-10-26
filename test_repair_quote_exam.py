import json
import pytest

from repair_quote_exam import save_repair_cart, load_repair_cart

def test_save_and_load_repair_cart(tmp_path):
    expected_cart = [
        {
            "item_name": "機油",
            "price": 450
        },
        {
            "item_name": "免費檢查",
            "price": 0
        }
    ]

    file_path = tmp_path / "cart.json"
    save_repair_cart(file_path, expected_cart)
    actual_cart = load_repair_cart(file_path)
    assert expected_cart == actual_cart

def test_load_missing_repair_cart(tmp_path):
    file_path = tmp_path / "missing.json"
    actual_cart = load_repair_cart(file_path)
    assert [] == actual_cart

def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "broken.json"
    with open(file_path, "w", encoding="utf-8") as cart_file:
        cart_file.write('{"item_name": "機油",}')
    with pytest.raises(json.JSONDecodeError):
        load_repair_cart(file_path)
def test_save_and_load_empty_cart(tmp_path):
    expected_cart = []
    file_path = tmp_path / "none.json"
    save_repair_cart(file_path, expected_cart)
    actual_cart = load_repair_cart(file_path)
    assert expected_cart == actual_cart
    assert file_path.is_file()

repair_cart = [
    {"item_name": "機油", "price": 450},
    {"item_name": "機油", "price": 650},
    {"item_name": "機油", "price": 700},
    {"item_name": "輪胎", "price": 1400},
    {"item_name": "免費檢查", "price": 0}
]
empty_cart = []

min_price_700 = 700
min_price_701 = 701
min_price_600 = 600

def count_unique_item_names(repair_cart, min_price):
    item_name = [repair_item["item_name"] for repair_item in repair_cart if repair_item["price"] >= min_price]
    count_unique_names = len(set(item_name))
    return count_unique_names

def test_count_unique_names_at_700():
    expected_count_2 = 2
    seven_zero_zero = count_unique_item_names(repair_cart, min_price_700)
    assert seven_zero_zero == expected_count_2

def test_count_unique_names_at_701():
    expected_count_1 = 1
    seven_zero_one = count_unique_item_names(repair_cart, min_price_701)
    assert seven_zero_one == expected_count_1

def test_count_unique_names_with_empty_cart():
    expected_count_0 = 0
    count_unique_item = count_unique_item_names(empty_cart, min_price_600)
    assert count_unique_item == expected_count_0
