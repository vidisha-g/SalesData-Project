# Sales Data Analysis (Python, No Pandas)

This project analyzes sales data stored in CSV files using Python's built-in `csv` module.  
It calculates:
- ✅ Total sales  
- ✅ Highest and lowest sales  
- ✅ City-wise sales totals (saved to a new CSV file)

## Files
- `SalesData.csv` → Input data (exported from Excel)
- `sales_analysis.py` → Main script
- `CityWiseSales.csv` → Output file (city-wise totals)
- `sales_data.xlsx` → Original Excel file with dashboard (optional)

## How to Run
1. Export your Excel sheet as `SalesData.csv`.
2. Place `SalesData.csv` in the same folder as `sales_analysis.py`.
3. Run the script:
   ```bash
   python sales_analysis.py
Output:

Printed: Total, Highest, Lowest sales

File generated: CityWiseSales.csv

Example Output
yaml
Copy
Edit
Total Sales: 98500
Highest Sale: City=Mumbai, Sales=15000
Lowest Sale: City=Jaipur, Sales=5000
City-wise sales saved to CityWiseSales.csv