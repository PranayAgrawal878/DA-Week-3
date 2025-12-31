# importng pandas and csv file
import pandas as pd
import csv
with open(r"C:\Users\sales_data.csv", "r") as file:
    reader = csv.reader(file)
df = pd.read_csv(r"C:\Users\sales_data.csv")
#3 metric
# 1 Average sales can be found by dividing total of column Total_sales with total of column quantity 
total_sales = df['Total_Sales'].sum()
total_quantity = df['Quantity'].sum()
average_sales = total_sales / total_quantity
#2 We can find the best seling product
# Group by Product and sum Total_Sales
product_sales = df.groupby('Product')['Total_Sales'].sum()
# Find best-selling product
BS = product_sales.max()
P = product_sales.idxmax()
# 3 We can also groupwise find which group had maximum sales of which product
# Region + Product wise total revenue
region_product_revenue = (
    df.groupby(['Region', 'Product'])['Total_Sales']
      .sum()
      .reset_index()
)
# Best product in each region by revenue
best_by_revenue = region_product_revenue.loc[
    region_product_revenue.groupby('Region')['Total_Sales'].idxmax()
]
print("\n Best Product by Revenue (Region-wise)")
print(best_by_revenue)
# Region + Product wise total quantity
region_product_quantity = (
    df.groupby(['Region', 'Product'])['Quantity']
      .sum()
      .reset_index()
)
# Best product in each region by quantity
best_by_quantity = region_product_quantity.loc[
    region_product_quantity.groupby('Region')['Quantity'].idxmax()
]
print("\n Most Sold Product by Quantity (Region-wise)")
print(best_by_quantity)
print("\n SALES ANALYSIS REPORT")
print(f'Average Sales                     : ₹{average_sales:,.2f}')
print(f"Best Selling Product (by Revenue) : {best_revenue_product}")
print(f"Total Revenue                     : ₹{best_revenue_value:,.2f}")
print(f"Most Sold Product (by Quantity)   : {best_quantity_product}")
print(f"Total Units Sold                  : {best_quantity_value}")
print(f'Best Selling product is {P} with total Sales of ₹{BS:,.2f}')