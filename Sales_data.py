import pandas as pd

# Load data
df = pd.read_csv(r"C:\Users\shubh\Desktop\Arena projects file document\3rd Week Project\cvs file\sales_data.csv")

# Clean missing values
df['Quantity'].fillna(df['Quantity'].mean(), inplace=True)

# Create Total_Sales column
df['Total_Sales'] = df['Quantity'] * df['Price']

# Calculate metrics
total_revenue = df['Total_Sales'].sum()
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
highest_sale = df['Total_Sales'].max()

# Print report
print("SALES REPORT")
print("-" * 30)
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best Selling Product: {best_product}")
print(f"Highest Single Sale: ₹{highest_sale}")
