import pandas as pd

def find_top3_products_by_value(df):
    #giá trị = unit price x quantity x (1-discount)
    df['TotalValue'] = df['UnitPrice'] * df['Quantity'] * (1-df['Discount'])
    product_value = df.groupby('ProductID')['TotalValue'].sum()
    #sắp xếp giảm dần theo giá trị và lấy top 3
    top3_products = product_value.sort_values(ascending=False).head(3)
    #chuyển đổi thành danh sách tuple
    result = []
    for product_id, total_value in top3_products.items():
        result.append((product_id, total_value))
    return result

df = pd.read_csv('dataset/SalesTransactions.csv')
result = find_top3_products_by_value(df)

print("== TOP 3 SẢN PHẨM BÁN RA CÓ GIÁ TRỊ LỚN NHẤT ===")
print("Thứ hạng\tProductID\tTổng giá trị")
print("-" * 45)
for i, (product_id, total_value) in enumerate(result,1):
    print(f"{i}\t\t{product_id}\t\t${total_value:.2f}")

print(f"\nTổng số sản phẩm trong dataset: {df['ProductID'].nunique()}")