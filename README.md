# 🚗 Vehicle Registration Analytics Dashboard
An interactive, investor-focused analytics dashboard for exploring India's vehicle registration trends across manufacturers, categories, and time periods. Built with Streamlit and Plotly for real-time data visualization and actionable business insights.
- <a href="https://drive.google.com/file/d/1RE7QT2D-PbwTF0msN7eR9lUFqqUiLU8j/view?usp=sharing">Demo Video</a>
## 📋 Project Overview
This dashboard provides comprehensive analysis of vehicle registration data in India, helping investors and analysts identify market trends, growth opportunities, and competitive dynamics in the automotive sector. The application processes registration data across different vehicle categories (2W, 3W, 4W) and major manufacturers to deliver actionable insights.

## 🛠 Tech Stack
- Frontend & Web App: Streamlit 1.28.1
- Data Processing: Pandas 2.1.3, NumPy 1.24.3
- Visualizations: Plotly 5.17.0 (Express & Graph Objects)
- Data Sources: CSV/Excel processing with openpyxl 3.1.2
- Web Scraping (Future): Requests 2.31.0, BeautifulSoup4 4.12.2, lxml 4.9.3
- Language: Python 3.10+

## 📁 Project Structure
vehicle-registration-dashboard/
├── main.py                    # Application entry point and module loader
├── requirements.txt           # Python dependencies
├── src/
│   ├── dashboard.py          # Streamlit UI components and visualizations
│   ├── data_processing.py    # Data processing, growth calculations, metrics
│   └── data_collection.py    # Data generation and collection utilities
├── data/
│   └── vehicle_registrations.csv  # Main dataset (auto-generated on first run)
└── README.md

## 🚀 Getting Started
### Prerequisites
- Python 3.10 or higher
- pip package manage

### Installation & SetUp
1. Clone the repository
```bash
git clone <repository-url>
cd vehicle-registration-dashboard
```
2. Install Dependencies
```bash
pip install -r requirements.txt
```
3. Create virtual environment
```bash
venv\Scripts\activate
```
4. Run the application
```bash
streamlit run main.py
```

## Key features
- Smart filtering system
- Comprehensive Analysis
- Investor intelligence
- Growth calculation methodology
- Investor insights discovered
