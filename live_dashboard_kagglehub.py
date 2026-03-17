import pandas as pd
import sqlite3
import os
from datetime import datetime
import kagglehub
import numpy as np

class LiveSalesDashboard:
    def __init__(self):
        self.db_path = 'live_sales_dashboard.db'
        self.kaggle_dataset = "ishanshrivastava28/superstore-sales"
    
    def download_kaggle_data(self):
        """Download Superstore dataset from Kaggle Hub"""
        print("Downloading Superstore dataset from Kaggle Hub...")
        
        try:
            # Download latest version using kagglehub
            path = kagglehub.dataset_download(self.kaggle_dataset)
            print(f"Path to dataset files: {path}")
            
            # Find the CSV file in the downloaded directory
            csv_files = [f for f in os.listdir(path) if f.endswith('.csv')]
            if csv_files:
                self.data_path = os.path.join(path, csv_files[0])
                print(f"Found dataset file: {self.data_path}")
                return True
            else:
                print("No CSV file found in downloaded dataset")
                return False
                
        except Exception as e:
            print(f"Kaggle Hub download failed: {e}")
            print("Falling back to sample data...")
            return False
    
    def process_superstore_data(self):
        """Process Superstore dataset to match our schema"""
        print("Processing Superstore dataset...")
        
        try:
            # Load the Superstore data with proper encoding
            raw_df = pd.read_csv(self.data_path, encoding='latin1')
            print(f"Loaded {len(raw_df)} rows from Superstore dataset")
            
            # Display dataset info
            print(f"Columns: {list(raw_df.columns)}")
            print(f"Date range: {raw_df['Order Date'].min()} to {raw_df['Order Date'].max()}")
            
            # Transform to match our schema
            processed_orders = self.transform_superstore_orders(raw_df)
            processed_customers = self.transform_superstore_customers(raw_df)
            processed_products = self.transform_superstore_products(raw_df)
            
            return processed_orders, processed_customers, processed_products
            
        except Exception as e:
            print(f"Error processing Superstore data: {e}")
            return self.create_sample_data()
    
    def transform_superstore_orders(self, raw_df):
        """Transform Superstore data to orders table schema"""
        orders = []
        
        # Map Superstore columns to our schema
        for _, row in raw_df.iterrows():
            order = {
                'Order ID': str(row.get('Order ID', '')),
                'Order Date': pd.to_datetime(row.get('Order Date')).strftime('%Y-%m-%d'),
                'Customer ID': str(row.get('Customer ID', '')),
                'Product ID': str(row.get('Product ID', '')),
                'Region': row.get('Region', 'Unknown'),
                'Sales Amount': float(row.get('Sales', 0)),
                'Quantity': int(row.get('Quantity', 0)),
                'Discount': float(row.get('Discount', 0)),
                'Profit': float(row.get('Profit', 0))
            }
            
            # Calculate revenue and profit margin
            order['Revenue'] = order['Sales Amount'] - (order['Sales Amount'] * order['Discount'])
            order['Profit Margin'] = (order['Profit'] / order['Revenue']) * 100 if order['Revenue'] > 0 else 0
            
            orders.append(order)
        
        return pd.DataFrame(orders)
    
    def transform_superstore_customers(self, raw_df):
        """Transform Superstore data to customers table schema"""
        customers = []
        
        # Get unique customers from the dataset
        unique_customers = raw_df[['Customer ID', 'Customer Name', 'Segment']].drop_duplicates()
        
        for _, row in unique_customers.iterrows():
            customer = {
                'Customer ID': str(row.get('Customer ID', '')),
                'Customer Name': str(row.get('Customer Name', '')),
                'Segment': str(row.get('Segment', 'Consumer'))
            }
            customers.append(customer)
        
        return pd.DataFrame(customers)
    
    def transform_superstore_products(self, raw_df):
        """Transform Superstore data to products table schema"""
        products = []
        
        # Get unique products from the dataset
        unique_products = raw_df[['Product ID', 'Product Name', 'Category', 'Sub-Category']].drop_duplicates()
        
        for _, row in unique_products.iterrows():
            product = {
                'Product ID': str(row.get('Product ID', '')),
                'Product Name': str(row.get('Product Name', '')),
                'Category': str(row.get('Category', 'Unknown')),
                'Sub-Category': str(row.get('Sub-Category', 'Unknown'))
            }
            products.append(product)
        
        return pd.DataFrame(products)
    
    def create_calendar_table(self):
        """Create calendar table for date analysis"""
        dates = []
        
        # Get date range from orders data
        conn = sqlite3.connect(self.db_path)
        try:
            orders_df = pd.read_sql('SELECT MIN("Order Date") as min_date, MAX("Order Date") as max_date FROM orders', conn)
            if not orders_df.empty and orders_df.iloc[0]['min_date']:
                start_date = pd.to_datetime(orders_df.iloc[0]['min_date'])
                end_date = pd.to_datetime(orders_df.iloc[0]['max_date'])
            else:
                start_date = datetime(2022, 1, 1)
                end_date = datetime.now()
        except:
            start_date = datetime(2022, 1, 1)
            end_date = datetime.now()
        finally:
            conn.close()
        
        current_date = start_date
        while current_date <= end_date:
            dates.append({
                'Date': current_date.strftime('%Y-%m-%d'),
                'Month': current_date.month,
                'Quarter': (current_date.month - 1) // 3 + 1,
                'Year': current_date.year,
                'MonthName': current_date.strftime('%B'),
                'DayOfWeek': current_date.weekday() + 1,
                'DayName': current_date.strftime('%A')
            })
            current_date += pd.Timedelta(days=1)
        
        return pd.DataFrame(dates)
    
    def create_sample_data(self):
        """Create sample data if Kaggle data fails"""
        print("Creating sample data...")
        try:
            from generate_dataset import generate_orders_table, generate_customers_table, generate_products_table, generate_calendar_table
            
            customers_df = generate_customers_table()
            products_df = generate_products_table()
            calendar_df = generate_calendar_table()
            orders_df = generate_orders_table(customers_df, products_df, calendar_df)
            
            return orders_df, customers_df, products_df
        except:
            print("Sample data generation failed, creating minimal dataset...")
            return self.create_minimal_data()
    
    def create_minimal_data(self):
        """Create minimal dataset as fallback"""
        print("Creating minimal dataset...")
        
        # Create minimal customers
        customers = pd.DataFrame([
            {'Customer ID': 'CUST0001', 'Customer Name': 'John Doe', 'Segment': 'Consumer'},
            {'Customer ID': 'CUST0002', 'Customer Name': 'Jane Smith', 'Segment': 'Corporate'},
            {'Customer ID': 'CUST0003', 'Customer Name': 'Bob Johnson', 'Segment': 'Home Office'}
        ])
        
        # Create minimal products
        products = pd.DataFrame([
            {'Product ID': 'PROD0001', 'Product Name': 'Laptop', 'Category': 'Technology', 'Sub-Category': 'Computers'},
            {'Product ID': 'PROD0002', 'Product Name': 'Desk Chair', 'Category': 'Furniture', 'Sub-Category': 'Chairs'},
            {'Product ID': 'PROD0003', 'Product Name': 'Notebook', 'Category': 'Office Supplies', 'Sub-Category': 'Paper'}
        ])
        
        # Create minimal orders
        orders = []
        for i in range(100):
            order = {
                'Order ID': f'ORD{i+1:04d}',
                'Order Date': (datetime.now() - pd.Timedelta(days=i%30)).strftime('%Y-%m-%d'),
                'Customer ID': np.random.choice(customers['Customer ID']),
                'Product ID': np.random.choice(products['Product ID']),
                'Region': np.random.choice(['North', 'South', 'East', 'West', 'Central']),
                'Sales Amount': np.random.uniform(50, 1000),
                'Quantity': np.random.randint(1, 10),
                'Discount': np.random.uniform(0, 0.2),
                'Profit': np.random.uniform(10, 200)
            }
            order['Revenue'] = order['Sales Amount'] - order['Discount']
            order['Profit Margin'] = (order['Profit'] / order['Revenue']) * 100
            orders.append(order)
        
        orders_df = pd.DataFrame(orders)
        return orders_df, customers, products
    
    def update_database(self):
        """Update database with latest data"""
        print(f"Updating live database at {datetime.now()}")
        
        # Download and process data
        if self.download_kaggle_data():
            orders_df, customers_df, products_df = self.process_superstore_data()
        else:
            orders_df, customers_df, products_df = self.create_sample_data()
        
        calendar_df = self.create_calendar_table()
        
        # Create database
        conn = sqlite3.connect(self.db_path)
        
        try:
            # Save to database
            orders_df.to_sql('orders', conn, if_exists='replace', index=False)
            customers_df.to_sql('customers', conn, if_exists='replace', index=False)
            products_df.to_sql('products', conn, if_exists='replace', index=False)
            calendar_df.to_sql('calendar', conn, if_exists='replace', index=False)
            
            # Create indexes
            cursor = conn.cursor()
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders("Customer ID")')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_orders_product ON orders("Product ID")')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_orders_date ON orders("Order Date")')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_calendar_date ON calendar(Date)')
            
            conn.commit()
            
            print(f"Database updated successfully!")
            print(f"Orders: {len(orders_df)} rows")
            print(f"Customers: {len(customers_df)} rows")
            print(f"Products: {len(products_df)} rows")
            
            # Show sample statistics
            print(f"\nDataset Statistics:")
            print(f"Total Sales: ${orders_df['Sales Amount'].sum():,.0f}")
            print(f"Total Profit: ${orders_df['Profit'].sum():,.0f}")
            print(f"Average Order Value: ${orders_df['Sales Amount'].mean():.0f}")
            print(f"Date range: {orders_df['Order Date'].min()} to {orders_df['Order Date'].max()}")
            
        except Exception as e:
            print(f"Error updating database: {e}")
            conn.rollback()
        finally:
            conn.close()
    
    def setup_automation(self):
        """Setup automated updates"""
        automation_script = '''#!/bin/bash
# Live Sales Dashboard Automation with Kaggle Hub
cd "$(dirname "$0")"
python3 live_dashboard_kagglehub.py
echo "Dashboard updated at $(date)"
'''
        
        with open('update_dashboard_kagglehub.sh', 'w') as f:
            f.write(automation_script)
        
        # Make executable
        os.chmod('update_dashboard_kagglehub.sh', 0o755)
        
        print("Automation script created: update_dashboard_kagglehub.sh")
        print("To schedule updates: crontab -e")
        print("Add: */30 * * * * /path/to/update_dashboard_kagglehub.sh")

if __name__ == "__main__":
    dashboard = LiveSalesDashboard()
    dashboard.update_database()
    dashboard.setup_automation()
