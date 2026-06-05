import streamlit as st
import pandas as pd
from datetime import datetime
from src.world_bank_api import WorldBankAPI
from src.visualizations import (
    plot_population_growth,
    plot_gdp_comparison,
    plot_literacy_rates,
    plot_development_indicators
)

# Page configuration
st.set_page_config(
    page_title="Global Population & Development Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.title("🌍 Global Population & Development Analytics Dashboard")
st.markdown("""
    This interactive dashboard visualizes global population growth, economic indicators, 
    literacy rates, and development metrics using **World Bank Open Data**.
""")

# Sidebar configuration
st.sidebar.header("📊 Dashboard Configuration")

# Initialize API
@st.cache_resource
def get_api():
    return WorldBankAPI()

api = get_api()

# Sidebar filters
st.sidebar.subheader("Select Indicators")
show_population = st.sidebar.checkbox("Population Growth", value=True)
show_gdp = st.sidebar.checkbox("GDP Comparison", value=True)
show_literacy = st.sidebar.checkbox("Literacy Rates", value=True)
show_development = st.sidebar.checkbox("Development Indicators", value=True)

# Year range selection
st.sidebar.subheader("Time Period")
col1, col2 = st.sidebar.columns(2)
with col1:
    start_year = st.number_input("Start Year", value=2010, min_value=1960, max_value=2023)
with col2:
    end_year = st.number_input("End Year", value=2023, min_value=1960, max_value=2023)

# Country selection
st.sidebar.subheader("Select Countries")
countries_input = st.sidebar.text_area(
    "Enter country names (comma-separated) or leave empty for all countries",
    placeholder="e.g., India, China, United States, Brazil",
    help="Supported: USA, China, India, Brazil, Japan, Germany, UK, France, etc."
)

if countries_input.strip():
    selected_countries = [c.strip() for c in countries_input.split(",") if c.strip()]
else:
    selected_countries = None

# Main content
try:
    if show_population:
        st.header("📈 Population Growth Trends")
        try:
            with st.spinner("Loading population data..."):
                pop_data = api.get_population_data(
                    countries=selected_countries,
                    start_year=start_year,
                    end_year=end_year
                )
            if pop_data is not None:
                fig = plot_population_growth(pop_data)
                st.plotly_chart(fig, width="stretch")
            else:
                st.warning("No population data available for selected filters")
        except Exception as e:
            st.error(f"Error loading population data: {str(e)}")

    if show_gdp:
        st.header("💰 GDP Comparison")
        try:
            with st.spinner("Loading GDP data..."):
                gdp_data = api.get_gdp_data(
                    countries=selected_countries,
                    start_year=start_year,
                    end_year=end_year
                )
            if gdp_data is not None:
                fig = plot_gdp_comparison(gdp_data)
                st.plotly_chart(fig, width="stretch")
            else:
                st.warning("No GDP data available for selected filters")
        except Exception as e:
            st.error(f"Error loading GDP data: {str(e)}")

    if show_literacy:
        st.header("📚 Literacy Rates")
        try:
            with st.spinner("Loading literacy data..."):
                literacy_data = api.get_literacy_data(
                    countries=selected_countries,
                    start_year=start_year,
                    end_year=end_year
                )
            if literacy_data is not None:
                fig = plot_literacy_rates(literacy_data)
                st.plotly_chart(fig, width="stretch")
            else:
                st.warning("No literacy data available for selected filters")
        except Exception as e:
            st.error(f"Error loading literacy data: {str(e)}")

    if show_development:
        st.header("🎯 Development Indicators")
        try:
            with st.spinner("Loading development indicators..."):
                dev_data = api.get_development_indicators(
                    countries=selected_countries,
                    start_year=start_year,
                    end_year=end_year
                )
            if dev_data is not None:
                fig = plot_development_indicators(dev_data)
                st.plotly_chart(fig, width="stretch")
            else:
                st.warning("No development indicator data available for selected filters")
        except Exception as e:
            st.error(f"Error loading development indicators: {str(e)}")

    # Footer
    st.divider()
    st.markdown("""
        **Data Source:** [World Bank Open Data](https://data.worldbank.org)
        
        **Last Updated:** """ + datetime.now().strftime("%B %d, %Y") + """
        
        *This dashboard is for educational and analytical purposes.*
    """)

except Exception as e:
    st.error(f"An unexpected error occurred: {str(e)}")
    st.info("Please refresh the page and try again.")
