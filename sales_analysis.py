"""
Basic Python Project: Sales Data Analysis (No pandas)
----------------------------------------------------
Processes SalesData.csv to calculate total sales, highest/lowest sale,
and city-wise sales totals.
"""

import csv

SALES_COLUMN = "TotalSales"
CITY_COLUMN = "City"

def read_sales_data(file_path):
    """Read CSV data into a list of dictionaries."""
    data = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

def calculate_total_sales(data):
    total = 0
    for row in data:
        try:
            total += float(row[SALES_COLUMN])
        except ValueError:
            pass
    return total

def find_highest_sale(data):
    highest = None
    for row in data:
        try:
            sales_value = float(row[SALES_COLUMN])
            if highest is None or sales_value > float(highest[SALES_COLUMN]):
                highest = row
        except ValueError:
            pass
    return highest

def find_lowest_sale(data):
    lowest = None
    for row in data:
        try:
            sales_value = float(row[SALES_COLUMN])
            if lowest is None or sales_value < float(lowest[SALES_COLUMN]):
                lowest = row
        except ValueError:
            pass
    return lowest

def sales_by_city(data):
    city_sales = {}
    for row in data:
        city = row[CITY_COLUMN]
        try:
            sales_value = float(row[SALES_COLUMN])
            city_sales[city] = city_sales.get(city, 0) + sales_value
        except ValueError:
            pass
    return city_sales

def save_city_sales(city_sales, output_file):
    with open(output_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([CITY_COLUMN, SALES_COLUMN])  # fixed column name
        for city, total in city_sales.items():
            writer.writerow([city, total])

if __name__ == "__main__":
    input_file = "SalesData.csv"  # Export Excel to CSV with these headers: City,TotalSales
    output_file = "CityWiseSales.csv"
    
    data = read_sales_data(input_file)
    
    total_sales = calculate_total_sales(data)
    highest = find_highest_sale(data)
    lowest = find_lowest_sale(data)
    city_sales = sales_by_city(data)
    
    print(f"Total Sales: {total_sales}")
    print(f"Highest Sale: City={highest[CITY_COLUMN]}, Sales={highest[SALES_COLUMN]}")
    print(f"Lowest Sale: City={lowest[CITY_COLUMN]}, Sales={lowest[SALES_COLUMN]}")
    
    save_city_sales(city_sales, output_file)
    print(f"City-wise sales saved to {output_file}")
