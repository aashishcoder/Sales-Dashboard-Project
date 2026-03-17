# Live Sales Dashboard

A real-time sales analytics dashboard powered by authentic Kaggle Superstore dataset. Features interactive visualizations, automated data updates, and mobile-responsive design.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Streamlit account (for cloud deployment)

### Local Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/live-sales-dashboard.git
cd live-sales-dashboard

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run streamlit_dashboard.py
```

### Live Demo
👉 **[View Live Dashboard](https://yourusername-live-sales-dashboard.streamlit.app)**

## 📊 Features

- **Real-time Analytics**: Live KPIs and performance metrics
- **Interactive Filters**: Region, category, and customer segmentation
- **Dynamic Visualizations**: Sales trends, regional performance, product analysis
- **Auto-refresh**: Updates every 5 minutes with fresh data
- **Mobile Responsive**: Works seamlessly on all devices

## 🛠️ Tech Stack

- **Data Source**: Kaggle Superstore Dataset (9,994 real orders)
- **Backend**: Python, SQLite, pandas
- **Frontend**: Streamlit, Plotly
- **Deployment**: Streamlit Cloud
- **Automation**: Cron jobs, Kaggle Hub API

## 📈 Business Insights

- **Total Revenue**: $2.3M across 4 years
- **Customer Segmentation**: Consumer, Corporate, Home Office
- **Product Categories**: Technology, Furniture, Office Supplies
- **Geographic Analysis**: Multi-regional performance tracking

## 🌐 Deployment

### Streamlit Cloud (Recommended)
1. Fork this repository
2. Connect your GitHub account to Streamlit Cloud
3. Deploy with one click

### Manual Deployment
```bash
# Install dependencies
pip install streamlit plotly pandas sqlite3 kagglehub

# Run locally
streamlit run streamlit_dashboard.py

# Deploy to Streamlit Cloud
streamlit run streamlit_dashboard.py --server.port 8501
```

## 📁 Project Structure

```
live-sales-dashboard/
├── streamlit_dashboard.py       # Main dashboard
├── live_dashboard_kagglehub.py  # Data ingestion
├── update_dashboard_kagglehub.sh # Automation script
├── requirements.txt             # Dependencies
├── LIVE_DEPLOYMENT_GUIDE.md     # Deployment guide
├── POWERBI_AUTOMATION_GUIDE.md  # Power BI setup
└── README.md                   # This file
```

## 🔧 Configuration

### Environment Setup
The dashboard automatically downloads data from Kaggle Hub. No manual configuration needed.

### Automation
Set up automatic updates:
```bash
# Add to crontab
crontab -e
# Add line: */30 * * * * /path/to/update_dashboard_kagglehub.sh
```

## 📱 Mobile Access

The dashboard is fully responsive and works on:
- Desktop browsers
- Tablets
- Mobile phones

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Contact

- **GitHub**: [@yourusername](https://github.com/yourusername)
- **LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- **Email**: your.email@example.com

---

⭐ **Star this repository if you find it helpful!**
