# 維修購物車
可以新增維修項目，計算總價，修改價格，刪除項目。
已驗證環境：macOS、Python 3.14.2。

## 安裝方式

請先安裝 Python，並在終端機進入專案資料夾。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## 執行程式
```bash
python3 repair_cart.py
```

## 測試方法

請先完成安裝Python，以及安裝requirements.txt的套件，並啟用環境。
測試涵蓋購物車、JSON 讀寫、CSV 加總與工單類別。

```bash
python3 -m pytest
```

## 工單功能

使用 RepairOrder 類別建立工單，可新增維修項目、計算總價，並將工單標記為已完成。
