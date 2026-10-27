import csv

with open("repair_items_practice.csv", "w", encoding="utf-8", newline="") as csv_file:
    writer = csv.writer(csv_file, lineterminator="\n")
    writer.writerow(["item_name", "price"])
    writer.writerow(["空氣濾芯", 350])
    writer.writerow(["機油", 450])
    writer.writerow(["輪胎", 1400])
with open("repair_items_practice.csv", "r", encoding="utf-8", newline="") as csv_file:
    reader = csv.reader(csv_file)
    next(reader, None)
    total_price = 0
    for row in reader:
        try:
            price = int(row[1])
        except ValueError:
            print("價格格式錯誤", row[1])
            raise
        print(price)
        total_price += price
    print(total_price)
