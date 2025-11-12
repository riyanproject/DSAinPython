# Number of transactions
N = 3

# Transaction data (product, unit cost, quantity)
data = [
    ("Apple", 10.0, 10),
    ("Orange", 2.5, 10),
    ("Apple", 5.0, 20)
]

sales_data = {}
total_sales = 0

for product, unit_cost, quantity in data:
    sale = unit_cost * quantity
    total_sales += sale
    
    if product in sales_data:
        sales_data[product] += sale
    else:
        sales_data[product] = sale

# Calculate average
average_sales = total_sales / N

# Find best-selling product
best_product = max(sales_data, key=sales_data.get)

# Output
print("Total Sales:", total_sales)
print("Average Sales:", round(average_sales, 2))
print("Best Selling Product:", best_product)