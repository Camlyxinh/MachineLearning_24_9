import pandas as pd 
def find_orders_within_range_sorted(df, minValue, maxValue, SortType=True):
    """
    Input: 
    - df: DataFrame chứa dữ liệu bán hàng 
    - minValue: tổng giá trị tối thiểu 
    - max Value: tổng giá trị tối đa
    - SortType: True --> sắp xếp tăng dần, False --> sắp xếp giảm dần 
    Output: 
    - Trả về dnah sách tuple(OrderID, TotalValue) của các hóa đơn thỏa điều kiện và được sắp xếp theo SortType
    """

    # Tính tổng giá trị từng đơn hàng 
    order_totals = df.groupby('OrderID'). apply(
        lambda x: (x['UnitPrice'] * x['Quantity'] * (1-x['Discount'])).sum()
    )

    # lojc dodwn hafng trong khoarng [minValue, max Value]
    orders_within_range = order_totals[(order_totals >= minValue) & (order_totals <= maxValue)]

    # sawps xeeps theo sorttype (true = tăng dần, flase = giảm dần)
    orders_sorted = orders_within_range.sort_values(ascending=SortType)

    #trả về danh sách tuple [OrderID, TotalValue],..]
    result = list(zip(orders_sorted.index, orders_sorted.values))

    return result


if __name__ == "__main__":
    df = pd.read_csv('dataset/SalesTransactions.csv')

    minValue = float(input("Nhập giá trị min: "))
    maxValue = float(input("Nhập giá trị max: "))
    sortType_input = input("Sắp xếp tăng dần? (y/n): ").strip().lower()
    SortType = True if sortType_input == "y" else False

    result = find_orders_within_range_sorted(df, minValue, maxValue, SortType)
    print('Danh sách hóa đơn trong phạm vi từ', minValue, 'đến', maxValue, ':')
    for order_id, total in result:
        print(f"- OrderID: {order_id,} Tổng giá trị: {total: .2f}")