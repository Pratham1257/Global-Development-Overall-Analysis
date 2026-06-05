# Global Population & Development Analytics Dashboard

A comprehensive Streamlit-based data analytics portal that visualizes population growth, GDP, literacy rates, and development indicators using **World Bank Open Data**.

## 🎯 Features

- **Population Growth Analysis**: Track population trends across countries over time
- **GDP Comparison**: Compare economic indicators between nations
- **Literacy Rate Visualization**: Analyze adult literacy rates globally
- **Development Indicators**: View multi-dimensional development metrics
- **Interactive Filters**: Select countries, time periods, and specific indicators
- **Real-time Data**: Fetches live data from World Bank API

## 📊 Indicators Tracked

- Total Population
- GDP (Current US$ and Constant 2015 US$)
- Adult Literacy Rate
- Life Expectancy at Birth
- Human Development Index
- Poverty Headcount Ratio
- Health Expenditure (% GDP)
- Education Expenditure (% GDP)

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/) - Interactive Python web framework
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Altair
- **API Integration**: World Bank Open Data REST API
- **Language**: Python 3.8+

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd global_api
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the Dashboard

Start the Streamlit application:

```bash
streamlit run main.py
```

The dashboard will open in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
global_api/
├── main.py                      # Main Streamlit application
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── src/
    ├── __init__.py             # Package initialization
    ├── world_bank_api.py       # World Bank API client
    └── visualizations.py       # Plotly visualization functions
```

## 🔗 API Reference

### World Bank API Endpoints

The project uses the World Bank Open Data API v2:
- **Base URL**: `https://api.worldbank.org/v2`
- **Documentation**: https://data.worldbank.org/developers/data-api-documentation

### Available Methods

```python
from src.world_bank_api import WorldBankAPI

api = WorldBankAPI()

# Population data
population_df = api.get_population_data(countries=["China", "India"], start_year=2010, end_year=2023)

# GDP data
gdp_df = api.get_gdp_data(countries=["United States", "Germany"], start_year=2010, end_year=2023)

# Literacy data
literacy_df = api.get_literacy_data(start_year=2010, end_year=2023)

# Development indicators
dev_df = api.get_development_indicators(countries=None, start_year=2010, end_year=2023)

# Get country list
countries_df = api.get_country_list()
```

## 📝 Usage Examples

### Example 1: Compare Population of Asian Countries

```bash
streamlit run main.py
# Enter in the sidebar: India, China, Japan, Indonesia, Pakistan
```

### Example 2: Analyze Development Trends (2010-2023)

- Use the sidebar to adjust the time period to 2010-2023
- Check the "Development Indicators" checkbox
- Leave countries empty to see global trends

### Example 3: GDP Comparison of G7 Nations

```
Country Input: United States, Japan, Germany, United Kingdom, France, Italy, Canada
Year Range: 2015-2023
```

## 📊 Data Sources

- **World Bank Open Data**: https://data.worldbank.org/
- All data is publicly available and free to use
- Data is updated regularly by the World Bank

## ⚙️ Configuration

### Adjusting Timeouts
Edit `src/world_bank_api.py`:
```python
api = WorldBankAPI(timeout=15)  # Increase to 15 seconds
```

### Adding Custom Indicators
In `src/world_bank_api.py`, add to the `INDICATORS` dictionary:
```python
INDICATORS = {
    ...
    "your_indicator": "INDICATOR_CODE",
}
```

Then create a method:
```python
def get_your_indicator_data(self, countries=None, start_year=2010, end_year=2023):
    return self._get_indicator_data(
        self.INDICATORS["your_indicator"],
        countries,
        start_year,
        end_year
    )
```

## 🐛 Troubleshooting

### Issue: "No data available"
- Check your internet connection
- Verify country names are correct (use official country names)
- World Bank API might have rate limiting; wait a moment and try again

### Issue: Slow data loading
- Reduce the number of countries selected
- Narrow the year range
- World Bank API may be slow depending on the query

### Issue: Module import errors
- Ensure all packages are installed: `pip install -r requirements.txt`
- Verify you're running from the correct directory

## 📈 Future Enhancements

- [ ] Add caching for improved performance
- [ ] Export data to CSV/Excel
- [ ] Add predictive analytics using ML models
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Mobile optimization
- [ ] Regional comparisons
- [ ] Correlation analysis between indicators

## 📄 License

This project uses public data from the World Bank. Ensure you comply with World Bank's data usage terms.

## 🤝 Contributing

Feel free to fork, modify, and submit improvements!

## 📧 Support

For issues or questions about the World Bank API, visit: https://data.worldbank.org/developers

## 🔍 See Also

- [Streamlit Documentation](https://docs.streamlit.io/)
- [World Bank Data API Docs](https://data.worldbank.org/developers/data-api-documentation)
- [Plotly Python Documentation](https://plotly.com/python/)

---

**Last Updated**: December 2025
