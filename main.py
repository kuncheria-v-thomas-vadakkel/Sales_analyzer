from src.data_loader import load_data
from src.analyzer import calculate_average_sales,calculate_best_month,calculate_total_sales

df = load_data("data/sales_data.csv")

print("Total Sales =",calculate_total_sales(df))
print("Average Sales =",calculate_average_sales(df))
print("Best Month =",calculate_best_month(df))