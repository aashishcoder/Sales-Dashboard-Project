# Power BI Automated Data Setup Guide

## Method 1: CSV Folder Connection (Recommended)

### Step 1: Set Up Folder Connection
1. Open Power BI Desktop
2. Get Data → Folder
3. Browse to your dataset folder: `/Users/aashishpandey/Desktop/sales Dash/CascadeProjects/windsurf-project/Sales-Dashboard-Project/dataset/`
4. Click "Transform Data"

### Step 2: Configure Power Query
In Power Query Editor:
1. Filter for CSV files only
2. Combine files using "Combine and Transform"
3. Set proper data types:
   - Order Date → Date/Time
   - Sales Amount → Decimal Number
   - Profit → Decimal Number
   - Quantity → Whole Number

### Step 3: Set Up Scheduled Refresh
1. Publish to Power BI Service
2. Go to Dataset → Settings → Scheduled Refresh
3. Set refresh frequency (Daily/Weekly)
4. Configure credentials if needed

## Method 2: Python Script Automation

### Step 1: Create Auto-Update Script
```python
# auto_update_powerbi.py
import pandas as pd
import os
from datetime import datetime

def update_data():
    print(f"Updating data at {datetime.now()}")
    
    # Regenerate dataset
    os.system("python3 generate_dataset.py")
    
    # Regenerate insights
    os.system("python3 generate_insights.py")
    
    print("Data update complete!")

if __name__ == "__main__":
    update_data()
```

### Step 2: Schedule with Cron (Mac/Linux)
```bash
# Edit crontab
crontab -e

# Add daily update at 2 AM
0 2 * * * cd /path/to/project && python3 auto_update_powerbi.py
```

## Method 3: Database Connection (Professional)

### Step 1: Convert CSV to SQLite
```python
# create_database.py
import sqlite3
import pandas as pd

# Create database connection
conn = sqlite3.connect('sales_dashboard.db')

# Load CSV files into database
orders_df = pd.read_csv('dataset/orders.csv')
customers_df = pd.read_csv('dataset/customers.csv')
products_df = pd.read_csv('dataset/products.csv')
calendar_df = pd.read_csv('dataset/calendar.csv')

# Save to database
orders_df.to_sql('orders', conn, if_exists='replace', index=False)
customers_df.to_sql('customers', conn, if_exists='replace', index=False)
products_df.to_sql('products', conn, if_exists='replace', index=False)
calendar_df.to_sql('calendar', conn, if_exists='replace', index=False)

conn.close()
print("Database created successfully!")
```

### Step 2: Connect Power BI to Database
1. Get Data → Database → SQLite
2. Browse to sales_dashboard.db
3. Select all tables
4. Create relationships as before

## Method 4: OneDrive Integration (Easiest)

### Step 1: Upload to OneDrive
1. Upload dataset folder to OneDrive for Business
2. Ensure CSV files maintain same names

### Step 2: Connect Power BI
1. Power BI → Get Data → OneDrive for Business
2. Select folder with CSV files
3. Enable automatic refresh

### Step 3: Configure Refresh
1. Publish to Power BI Service
2. Dataset Settings → Scheduled Refresh
3. Set frequency and credentials

## Automated Refresh Setup

### Power BI Service Configuration
1. Publish to Power BI Service
2. Dataset Settings → Gateway Connection
3. Scheduled Refresh → Configure:
   - Refresh frequency: Daily/Weekly
   - Time zone: Your local time
   - Notification email: Your email

### Quick Start - Recommended Approach

For Immediate Automation:
```bash
# 1. Create database
python3 create_database.py

# 2. Set up Power BI database connection
# 3. Configure scheduled refresh in Power BI Service
```

### Real-Time Updates

### Option 1: Power Automate Integration
1. Create Power Automate flow
2. Trigger: When file is created (OneDrive/SharePoint)
3. Action: Update Power BI dataset
4. Set up automatic data refresh

### Option 2: API Integration
1. Create Power BI streaming dataset
2. Use REST API to push real-time data
3. Set up automated data pipeline

## Troubleshooting

### Common Issues:
1. Permission Denied: Check file/folder permissions
2. Gateway Not Connected: Install and configure Power BI Gateway
3. Data Type Mismatches: Ensure consistent data types
4. Refresh Failures: Check error logs in Power BI Service

### Best Practices:
1. Use consistent file names
2. Maintain same column structure
3. Test refresh in Power BI Desktop first
4. Monitor refresh history in Power BI Service

## Implementation Steps

### For Your Current Project:

1. **Create Database**:
   ```bash
   python3 create_database.py
   ```

2. **Connect Power BI**:
   - Get Data → Database → SQLite
   - Select sales_dashboard.db
   - Load all 4 tables

3. **Set Relationships**:
   - Orders ↔ Customers
   - Orders ↔ Products  
   - Orders ↔ Calendar

4. **Publish & Schedule**:
   - Publish to Power BI Service
   - Configure scheduled refresh

This setup will give you fully automated data updates in Power BI!
