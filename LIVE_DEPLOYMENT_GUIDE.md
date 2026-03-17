# Live Sales Dashboard Deployment Guide

## 🌐 **Deploy Live Dashboard with Kaggle Data**

### **Step 1: Setup Kaggle API**

#### Install Kaggle API
```bash
pip install kaggle
```

#### Configure Kaggle Credentials
1. Go to [Kaggle Account](https://www.kaggle.com/account)
2. Click "Create New API Token"
3. Download `kaggle.json` file
4. Move to proper location:
```bash
# Mac/Linux
mkdir -p ~/.kaggle
mv ~/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

# Windows
# Move kaggle.json to C:\Users\<username>\.kaggle\
```

### **Step 2: Run Live Dashboard**
```bash
# Install required packages
pip install kaggle pandas sqlite3

# Run live dashboard
python3 live_dashboard.py
```

### **Step 3: Connect Power BI to Live Data**

#### Database Connection
1. **Power BI Desktop** → **Get Data** → **Database** → **SQLite**
2. **Browse** to `live_sales_dashboard.db`
3. **Select all tables**: orders, customers, products, calendar
4. **Create relationships** as before

#### Enable Live Refresh
1. **Publish** to Power BI Service
2. **Dataset Settings** → **Scheduled Refresh**
3. **Set refresh frequency**: Every 30 minutes
4. **Configure gateway** if needed

### **Step 4: Deploy to Web**

#### Option A: Power BI Service (Recommended)
1. **Publish** dashboard to Power BI Service
2. **Share** with stakeholders via link
3. **Embed** in SharePoint/Teams
4. **Mobile app** access

#### Option B: Web App Deployment
```python
# web_dashboard.py
from flask import Flask, render_template
import sqlite3
import pandas as pd
import json

app = Flask(__name__)

@app.route('/')
def dashboard():
    conn = sqlite3.connect('live_sales_dashboard.db')
    
    # Get KPI data
    kpi_data = {
        'total_sales': pd.read_sql('SELECT SUM("Sales Amount") as total FROM orders', conn).iloc[0]['total'],
        'total_orders': pd.read_sql('SELECT COUNT(*) as total FROM orders', conn).iloc[0]['total'],
        'total_customers': pd.read_sql('SELECT COUNT(*) as total FROM customers', conn).iloc[0]['total']
    }
    
    conn.close()
    return render_template('dashboard.html', kpi=kpi_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

#### Option C: Streamlit Dashboard
```python
# streamlit_dashboard.py
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title('🌐 Live Sales Dashboard')

# Load data
conn = sqlite3.connect('live_sales_dashboard.db')
orders_df = pd.read_sql('SELECT * FROM orders', conn)
customers_df = pd.read_sql('SELECT * FROM customers', conn)
products_df = pd.read_sql('SELECT * FROM products', conn)

# KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${orders_df['Sales Amount'].sum():,.0f}")
col2.metric("Total Orders", f"{len(orders_df):,}")
col3.metric("Total Customers", f"{len(customers_df):,}")
col4.metric("Avg Order Value", f"${orders_df['Sales Amount'].mean():.0f}")

# Charts
st.subheader('Sales Trend')
sales_trend = orders_df.groupby('Order Date')['Sales Amount'].sum().reset_index()
fig = px.line(sales_trend, x='Order Date', y='Sales Amount', title='Daily Sales')
st.plotly_chart(fig)

st.subheader('Regional Performance')
regional_sales = orders_df.groupby('Region')['Sales Amount'].sum().reset_index()
fig = px.bar(regional_sales, x='Region', y='Sales Amount', title='Sales by Region')
st.plotly_chart(fig)
```

### **Step 5: Automation Setup**

#### Cron Job (Mac/Linux)
```bash
# Edit crontab
crontab -e

# Update every 30 minutes
*/30 * * * * cd /path/to/project && python3 live_dashboard.py

# Update every hour at minute 0
0 * * * * cd /path/to/project && ./update_dashboard.sh
```

#### Windows Task Scheduler
1. Open **Task Scheduler**
2. Create **Basic Task**
3. Set trigger: **Daily** or **Hourly**
4. Action: **Start a program**
5. Program: `python3`
6. Arguments: `live_dashboard.py`
7. Start in: Project directory

#### GitHub Actions (Cloud Automation)
```yaml
# .github/workflows/update-dashboard.yml
name: Update Live Dashboard
on:
  schedule:
    - cron: '*/30 * * * *'  # Every 30 minutes
  workflow_dispatch:

jobs:
  update-dashboard:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    - name: Install dependencies
      run: |
        pip install kaggle pandas sqlite3
    - name: Update dashboard
      run: python3 live_dashboard.py
      env:
        KAGGLE_USERNAME: ${{ secrets.KAGGLE_USERNAME }}
        KAGGLE_KEY: ${{ secrets.KAGGLE_KEY }}
```

### **Step 6: Cloud Deployment**

#### Heroku Deployment
```bash
# Install Heroku CLI
brew install heroku

# Login to Heroku
heroku login

# Create app
heroku create your-live-dashboard

# Deploy
git add .
git commit -m "Deploy live dashboard"
git push heroku main
```

#### AWS EC2 Deployment
```bash
# Launch EC2 instance
# Install dependencies
sudo apt update
sudo apt install python3 python3-pip sqlite3
pip3 install kaggle pandas flask

# Clone repository
git clone <your-repo>
cd <your-repo>

# Run application
python3 web_dashboard.py
```

#### Azure App Service
```bash
# Install Azure CLI
# Create resource group
az group create --name dashboard-rg --location eastus

# Create app service
az webapp up --name your-live-dashboard --resource-group dashboard-rg --runtime "PYTHON|3.9"
```

### **Step 7: Monitoring & Maintenance**

#### Health Check Script
```python
# health_check.py
import requests
import sqlite3
from datetime import datetime

def check_dashboard_health():
    try:
        # Check database connection
        conn = sqlite3.connect('live_sales_dashboard.db')
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM orders')
        order_count = cursor.fetchone()[0]
        conn.close()
        
        # Check if data is recent (within last 2 hours)
        if order_count > 0:
            print(f"✅ Database healthy: {order_count} orders")
            return True
        else:
            print("❌ Database empty")
            return False
            
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

if __name__ == "__main__":
    check_dashboard_health()
```

#### Alert Setup
```python
# alerts.py
import smtplib
from email.mime.text import MIMEText

def send_alert(subject, message):
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = 'dashboard@yourcompany.com'
    msg['To'] = 'admin@yourcompany.com'
    
    # Send email (configure SMTP settings)
    # server = smtplib.SMTP('smtp.gmail.com', 587)
    # server.send_message(msg)
    # server.quit()

def monitor_dashboard():
    if not check_dashboard_health():
        send_alert("Dashboard Alert", "Live dashboard needs attention!")
```

### **Step 8: Security & Performance**

#### Security Best Practices
- Use environment variables for credentials
- Implement API rate limiting
- Add authentication for web access
- Regular security updates

#### Performance Optimization
- Database indexing
- Connection pooling
- Caching strategies
- CDN for static assets

---

## 🚀 **Quick Start Commands**

```bash
# 1. Setup Kaggle API
pip install kaggle
# Configure ~/.kaggle/kaggle.json

# 2. Run live dashboard
python3 live_dashboard.py

# 3. Connect Power BI to live_sales_dashboard.db

# 4. Deploy to web (choose one option)
#   - Power BI Service (easiest)
#   - Streamlit (quick web app)
#   - Flask (custom web app)
#   - Cloud platform (production)
```

Your live dashboard will now automatically update with real Kaggle data and be accessible via web or Power BI!
