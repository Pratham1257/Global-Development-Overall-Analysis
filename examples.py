# Example usage of the World Bank API

from src.world_bank_api import WorldBankAPI
import pandas as pd

def main():
    # Initialize API client
    api = WorldBankAPI()
    
    # Example 1: Get population data for specific countries
    print("=== Population Data ===")
    pop_data = api.get_population_data(
        countries=["India", "China", "United States"],
        start_year=2015,
        end_year=2023
    )
    if pop_data is not None:
        print(pop_data.head())
        print(f"\nShape: {pop_data.shape}")
    
    # Example 2: Get GDP data
    print("\n=== GDP Data ===")
    gdp_data = api.get_gdp_data(
        countries=["United States", "Germany", "Japan"],
        start_year=2010,
        end_year=2023
    )
    if gdp_data is not None:
        print(gdp_data.head())
    
    # Example 3: Get literacy rates
    print("\n=== Literacy Rates ===")
    literacy_data = api.get_literacy_data(
        countries=["Brazil", "Mexico", "Argentina"],
        start_year=2010,
        end_year=2023
    )
    if literacy_data is not None:
        print(literacy_data.head())
    
    # Example 4: Get life expectancy
    print("\n=== Life Expectancy ===")
    life_exp = api.get_life_expectancy_data(
        countries=None,  # All countries
        start_year=2020,
        end_year=2023
    )
    if life_exp is not None:
        print(f"Total records: {len(life_exp)}")
        print(life_exp.head())
    
    # Example 5: Get list of all countries
    print("\n=== Available Countries ===")
    countries = api.get_country_list()
    if countries is not None:
        print(f"Total countries: {len(countries)}")
        print(countries.head(10))

if __name__ == "__main__":
    main()
