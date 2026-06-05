# Package initialization file
from .world_bank_api import WorldBankAPI
from .visualizations import (
    plot_population_growth,
    plot_gdp_comparison,
    plot_literacy_rates,
    plot_development_indicators,
    plot_comparison_by_year
)

__all__ = [
    "WorldBankAPI",
    "plot_population_growth",
    "plot_gdp_comparison",
    "plot_literacy_rates",
    "plot_development_indicators",
    "plot_comparison_by_year"
]
