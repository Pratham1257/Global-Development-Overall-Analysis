import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import Optional

def plot_population_growth(data: pd.DataFrame) -> go.Figure:
    """
    Create line chart for population growth trends
    """
    if data is None or data.empty:
        return go.Figure().add_annotation(text="No data available")
    
    fig = px.line(
        data,
        x="year",
        y="value",
        color="country",
        title="Population Growth Over Time",
        labels={"value": "Population (millions)", "year": "Year"},
        markers=True,
        height=500
    )
    
    fig.update_yaxes(title_text="Population (millions)")
    fig.update_layout(
        hovermode="x unified",
        template="plotly_white",
        font=dict(size=12)
    )
    
    return fig


def plot_gdp_comparison(data: pd.DataFrame) -> go.Figure:
    """
    Create bar and line chart for GDP comparison
    """
    if data is None or data.empty:
        return go.Figure().add_annotation(text="No data available")
    
    # Get latest year data for bar chart
    latest_year = data["year"].max()
    latest_data = data[data["year"] == latest_year].sort_values("value", ascending=False).head(10)
    
    fig = px.bar(
        latest_data,
        x="value",
        y="country",
        orientation="h",
        title=f"Top 10 Countries by GDP ({int(latest_year)})",
        labels={"value": "GDP (current US$)", "country": "Country"},
        height=500
    )
    
    fig.update_layout(
        hovermode="y unified",
        template="plotly_white",
        font=dict(size=12),
        xaxis_title="GDP (Billions USD)"
    )
    
    return fig


def plot_literacy_rates(data: pd.DataFrame) -> go.Figure:
    """
    Create visualization for literacy rates
    """
    if data is None or data.empty:
        return go.Figure().add_annotation(text="No data available")
    
    fig = px.scatter(
        data,
        x="year",
        y="value",
        color="country",
        title="Adult Literacy Rates by Country",
        labels={"value": "Literacy Rate (%)", "year": "Year"},
        size_max=60,
        height=500
    )
    
    fig.update_yaxes(
        title_text="Literacy Rate (%)",
        range=[0, 105]
    )
    
    fig.update_layout(
        hovermode="x unified",
        template="plotly_white",
        font=dict(size=12)
    )
    
    return fig


def plot_development_indicators(data: pd.DataFrame) -> go.Figure:
    """
    Create heatmap for development indicators comparison
    """
    if data is None or data.empty:
        return go.Figure().add_annotation(text="No data available")
    
    # Ensure we have a clean DataFrame with proper columns
    df = data.reset_index(drop=True).copy()
    
    # Sort by year descending and drop duplicates to get latest data per country-indicator
    df = df.sort_values('year', ascending=False)
    latest_data = df.drop_duplicates(subset=['country', 'indicator'], keep='first')
    
    # Pivot to create heatmap structure
    heatmap_data = latest_data.pivot_table(
        index="country",
        columns="indicator",
        values="value",
        aggfunc="first"
    ).dropna(how='all')
    
    if heatmap_data.empty:
        return go.Figure().add_annotation(text="No data available for heatmap")
    
    # Limit to top 20 countries by data availability
    heatmap_data = heatmap_data.head(20)
    
    # Normalize data to 0-100 scale for better visualization
    heatmap_data_normalized = heatmap_data.copy()
    for col in heatmap_data.columns:
        min_val = heatmap_data[col].min()
        max_val = heatmap_data[col].max()
        if max_val - min_val > 0:
            heatmap_data_normalized[col] = (heatmap_data[col] - min_val) / (max_val - min_val) * 100
    
    fig = go.Figure(
        data=go.Heatmap(
            z=heatmap_data_normalized.values,
            x=heatmap_data_normalized.columns,
            y=heatmap_data_normalized.index,
            colorscale="RdYlGn",
            colorbar=dict(title="Development Index (0-100)")
        )
    )
    
    fig.update_layout(
        title="Development Indicators Heatmap (Latest Available Data)",
        xaxis_title="Indicator",
        yaxis_title="Country",
        height=600,
        template="plotly_white"
    )
    
    return fig


def plot_comparison_by_year(
    data: pd.DataFrame,
    countries: Optional[list] = None
) -> go.Figure:
    """
    Create comparison chart between countries over time
    """
    if data is None or data.empty:
        return go.Figure().add_annotation(text="No data available")
    
    if countries:
        data = data[data["country"].isin(countries)]
    
    fig = px.line(
        data,
        x="year",
        y="value",
        color="country",
        title="Country Comparison Over Time",
        labels={"value": "Value", "year": "Year"},
        markers=True,
        height=500
    )
    
    fig.update_layout(
        hovermode="x unified",
        template="plotly_white",
        font=dict(size=12)
    )
    
    return fig
