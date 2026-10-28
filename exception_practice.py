try:
    price = int(input("取得輸入"))
except ValueError:
    print("請輸入數字")
else:
    print(price)
finally:
	print("本次輸入處理結束")
