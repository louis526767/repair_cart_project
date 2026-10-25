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
