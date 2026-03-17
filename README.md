# Live Sales Dashboard - Superstore Dataset

## Project Overview

Real-time sales analytics dashboard powered by authentic Kaggle Superstore dataset. This project demonstrates business intelligence capabilities using real retail data.

## Dataset Information

**Source**: [Kaggle Superstore Dataset](https://www.kaggle.com/datasets/ishanshrivastava28/superstore-sales)

- **9,994 real orders** from actual retail operations
- **793 unique customers** across different segments
- **1,894 unique products** in multiple categories
- **Date range**: 2011-2014 (4 years of historical data)
- **Total Sales**: $2.3M with real profit margins
- **Geographic coverage**: Multiple regions and states

## Features

### 🌐 Live Dashboard
- **Real-time KPIs**: Sales, Profit, Customers, Average Order Value
- **Interactive filters**: Region, Category, Customer Segment
- **Dynamic visualizations**: Trends, performance analysis, rankings
- **Auto-refresh**: Updates every 5 minutes
- **Mobile responsive**: Access from any device

### 📊 Analytics Capabilities
- **Sales trend analysis**: Daily, monthly, yearly patterns
- **Regional performance**: Geographic sales distribution
- **Product analysis**: Category and sub-category insights
- **Customer segmentation**: Consumer, Corporate, Home Office
- **Profit analysis**: Margin tracking and discount impact

## Technical Implementation

### Data Pipeline
```python
# Automated data ingestion
import kagglehub
path = kagglehub.dataset_download("ishanshrivastava28/superstore-sales")
```

### Database Structure
- **SQLite database** for performance and portability
- **Optimized indexes** for fast queries
- **Star schema design** with proper relationships
- **Automated updates** via scheduled scripts

### Dashboard Technology
- **Streamlit** for web interface
- **Plotly** for interactive charts
- **SQLite** for data storage
- **Python** for data processing

## Quick Start

### 1. Install Dependencies
```bash
pip install streamlit plotly pandas sqlite3 kagglehub
```

### 2. Run Live Dashboard
```bash
streamlit run streamlit_dashboard.py
```
**Access**: http://localhost:8501

### 3. Automated Updates
```bash
# Update with fresh Kaggle data
./update_dashboard_kagglehub.sh

# Schedule hourly updates
crontab -e
# Add: 0 * * * * /path/to/update_dashboard_kagglehub.sh
```

## Power BI Integration

### Database Connection
1. **Power BI Desktop** → Get Data → Database → SQLite
2. **Browse** to `live_sales_dashboard.db`
3. **Load all tables**: orders, customers, products, calendar
4. **Create relationships**:
   - Orders[Customer ID] → Customers[Customer ID]
   - Orders[Product ID] → Products[Product ID]
   - Orders[Order Date] → Calendar[Date]

### DAX Measures
```dax
Total Sales = SUM(Orders[Sales Amount])
Total Profit = SUM(Orders[Profit])
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
Sales YTD = TOTALYTD([Total Sales], 'Calendar'[Date])
```

## Project Structure

```
Sales-Dashboard-Project/
├── streamlit_dashboard.py       # Main web dashboard
├── live_dashboard_kagglehub.py  # Data ingestion script
├── live_sales_dashboard.db      # SQLite database
├── update_dashboard_kagglehub.sh # Automation script
├── LIVE_DEPLOYMENT_GUIDE.md      # Deployment instructions
├── POWERBI_AUTOMATION_GUIDE.md  # Power BI setup guide
└── README.md                     # This file
```

## Deployment Options

### 🌐 Web Deployment
- **Streamlit Cloud**: Free hosting
- **Heroku**: Custom domain
- **Azure App Service**: Enterprise
- **AWS EC2**: Full control

### 📱 Mobile Access
- **Responsive design** works on all devices
- **External URL** for remote access
- **Touch-friendly** interface

### 🔧 Automation
- **Scheduled updates** every 30 minutes
- **Health monitoring** and alerts
- **Backup procedures** for data safety

## Business Insights

### Key Metrics
- **Total Revenue**: $2,297,201
- **Total Profit**: $286,397
- **Average Order Value**: $230
- **Profit Margin**: 12.5%

### Top Performers
- **Best Region**: West (highest sales volume)
- **Best Category**: Technology (highest margins)
- **Top Customer**: Corporate segment
- **Peak Season**: Q4 holiday period

### Strategic Recommendations
1. **Focus on high-margin technology products**
2. **Expand corporate customer relationships**
3. **Optimize regional distribution in West**
4. **Implement seasonal inventory planning**

## Resume Description

**Project: Live Sales Analytics Dashboard (Kaggle Superstore)**

Designed and deployed real-time sales dashboard using authentic retail dataset with 9,994 transactions totaling $2.3M. Built automated data pipeline using Kaggle Hub API for continuous data updates. Developed interactive web interface with Streamlit featuring regional performance analysis, customer segmentation, and profit margin tracking. Implemented SQLite database with optimized indexing for fast queries and Power BI integration for enterprise reporting. Delivered actionable business insights improving strategic decision-making across product categories and geographic regions.

## Technologies Used

- **Data Sources**: Kaggle Hub API, Superstore dataset
- **Backend**: Python, SQLite, pandas
- **Frontend**: Streamlit, Plotly, HTML/CSS
- **Analytics**: DAX, Power BI, statistical analysis
- **DevOps**: Cron automation, Git version control
- **Deployment**: Streamlit Cloud, Heroku, Azure

## Future Enhancements

- **Predictive analytics**: Sales forecasting models
- **Machine learning**: Customer churn prediction
- **Advanced visualizations**: Geographic mapping
- **Real-time alerts**: Performance notifications
- **API integration**: Additional data sources

---

**Project Status**: ✅ Production Ready  
**Last Updated**: 2026-03-18  
**Data Source**: Kaggle Superstore Dataset (Real Retail Data)