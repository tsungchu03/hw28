import pandas as pd

df = pd.read_csv("SuperMarket Analysis.csv")

print(f"資料總筆數與欄位數: {df.shape}")
print("-" * 30)
print("前五筆資料內容:")
print(df.head()) 
print("-" * 30)

filtered_df = df[(df['Branch'].str.startswith('A')) & (df['Customer type'] == 'Member')]

product_line_stats = filtered_df.groupby('Product line').agg(
    Total_Sales=('Sales', 'sum'),
    Average_Rating=('Rating', 'mean')
).round(2).reset_index()

print("各產品線的總銷售額與平均評分：")
print(product_line_stats)
print("-" * 30)

city_gender_stats = filtered_df.groupby(['City', 'Gender']).agg(
    Average_Sales=('Sales', 'mean'),
    Transaction_Count=('Sales', 'count')
).round(2).reset_index()

print("依 City 與 Gender 分組的平均銷售額與交易筆數：")
print(city_gender_stats)
print("-" * 30)

highest_sales_idx = product_line_stats['Total_Sales'].idxmax()
best_product_line = product_line_stats.loc[highest_sales_idx]

print(f"總銷售額最高的產品線為：{best_product_line['Product line']}")
print(f"總銷售額：{best_product_line['Total_Sales']}")
print("-" * 30)

product_line_stats.to_csv('0520_pandas_3OK.CSV', index=False, encoding='utf-8-sig')