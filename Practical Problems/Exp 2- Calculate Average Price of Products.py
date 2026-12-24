import numpy as np

sales = np.zeros((3, 3), dtype=float)

print("Enter prices for 3 products with 3 sales each")

for i in range(3):
    print("Product", i + 1)
    for j in range(3):
        sales[i][j] = float(input("Enter price: "))

print("\nSales Matrix:")
print(sales)

total = np.sum(sales)
count = sales.size

average_price = total / count

print("\nTotal Sales Value:", total)
print("Number of Products Sold:", count)
print("Average Price:", average_price)
