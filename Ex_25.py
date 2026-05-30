import pandas as pd

df = pd.read_csv("Grocery_Inventory_and_Sales_Dataset.csv")

df["Unit_Price"]=(
    df["Unit_Price"]
    .replace(r"[\$,]", "", regex=True)
    .astype(float)
)

df["Total_Inventory_Value"]=(
    df["Stock_Quantity"] *
    df["Unit_Price"]
)

print("=" * 50)
print("每個商品的總庫存價值")
print("=" * 50)

print(
    df[
        [
            "Product_ID",
            "Product_Name",
            "Stock_Quantity",
            "Unit_Price",
            "Total_Inventory_Value"
        ]
    ]
)


best_seller=df.loc[
    df["Sales_Volume"].idxmax()
]

print("\n")
print("=" * 50)
print("最暢銷商品")
print("=" * 50)

print("商品名稱：", best_seller["Product_Name"])
print("銷售量：", best_seller["Sales_Volume"])

df["Revenue"]=(
    df["Sales_Volume"] *
    df["Unit_Price"]
)

df["Revenue_90_Discount"]=(
    df["Revenue"] * 0.9
)

total_revenue=df["Revenue"].sum()
discount_revenue=df["Revenue_90_Discount"].sum()

print("\n")
print("=" * 50)
print("收入分析")
print("=" * 50)

print(f"原始總收入：${total_revenue:,.2f}")
print(f"9折後總收入：${discount_revenue:,.2f}")


df.to_csv(
    "analysis_result.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n結果輸出：analysis_result.csv")