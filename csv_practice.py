import csv

def calculate_csv_total_price(file_name):
    with open(file_name, "r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)
        total_price = 0
        for row in reader:
            try:
                price = int(row[1])
            except ValueError:
                print("價格格式錯誤", row[1])
                raise
            total_price += price
    return total_price

def main():
    with open("repair_items_practice.csv", "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file, lineterminator="\n")
        writer.writerow(["item_name", "price"])
        writer.writerow(["空氣濾芯", 350])
        writer.writerow(["機油", 450])
        writer.writerow(["輪胎", 1400])

    total_price = calculate_csv_total_price("repair_items_practice.csv")
    print(total_price)

if __name__ == "__main__":
    main()
