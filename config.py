# Configuration settings for the Global Population & Development Dashboard

# API Configuration
API_TIMEOUT = 10  # seconds
API_MAX_RETRIES = 3

# World Bank API
WORLD_BANK_BASE_URL = "https://api.worldbank.org/v2"
WORLD_BANK_TIMEOUT = 10

# Dashboard Configuration
DEFAULT_START_YEAR = 2010
DEFAULT_END_YEAR = 2023
MIN_YEAR = 1960
MAX_YEAR = 2023

# Default countries for demo (if none selected)
DEFAULT_COUNTRIES = [
    "China",
    "India",
    "United States",
    "Indonesia",
    "Brazil"
]

# Visualization settings
PLOTLY_TEMPLATE = "plotly_white"
CHART_HEIGHT = 500
HEATMAP_HEIGHT = 600

# Page configuration
PAGE_TITLE = "Global Population & Development Dashboard"
PAGE_ICON = "🌍"

# Data caching
CACHE_TTL = 3600  # seconds (1 hour)
