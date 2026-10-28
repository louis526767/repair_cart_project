import csv
import pytest
from csv_practice import calculate_csv_total_price

def test_calculate_csv_total_price(tmp_path):
    file_path = tmp_path / "item.csv"
    with open(file_path, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["item_name", "price"])
        writer.writerow(["空氣濾芯", 350])
        writer.writerow(["機油", 450])
        writer.writerow(["輪胎", 1400])

    actual_total_price = calculate_csv_total_price(file_path)
    expected_total_price = 2200
    assert expected_total_price == actual_total_price


def test_calculate_csv_total_price_with_invalid_price(tmp_path):
    file_path = tmp_path / "item.csv"
    with open(file_path, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["item_name", "price"])
        writer.writerow(["機油", "abc"])

    with pytest.raises(ValueError):
        calculate_csv_total_price(file_path)



def test_calculate_csv_total_price_with_header_only(tmp_path):
    file_path = tmp_path / "empty_cart.csv"
    with open(file_path, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["item_name", "price"])
    expected_total_price = 0
    actual_total_price = calculate_csv_total_price(file_path)
    assert expected_total_price == actual_total_price
