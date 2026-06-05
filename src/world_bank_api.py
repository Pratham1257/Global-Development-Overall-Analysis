import requests
import pandas as pd
from typing import Optional, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WorldBankAPI:
    """
    Interface for World Bank Open Data API
    Documentation: https://data.worldbank.org/developers/data-api-documentation
    """
    
    BASE_URL = "https://api.worldbank.org/v2"
    
    # Indicator codes for common development metrics
    INDICATORS = {
        "population": "SP.POP.TOTL",  # Total population
        "gdp_current": "NY.GDP.MKTP.CD",  # GDP (current US$)
        "gdp_constant": "NY.GDP.MKTP.KN",  # GDP (constant 2015 US$)
        "literacy_rate": "SE.ADT.LITR.ZS",  # Literacy rate (adult)
        "life_expectancy": "SP.DYN.LE00.IN",  # Life expectancy at birth
        "hdi": "HD.HCI.OVRL",  # Human Development Index
        "poverty_rate": "SI.POV.DDAY",  # Poverty headcount ratio
        "health_exp": "SH.XPD.CHEX.GD.ZS",  # Health expenditure % GDP
        "education_exp": "SE.XPD.TOTL.GD.ZS",  # Education expenditure % GDP
    }
    
    # Common country name to ISO3 code mapping
    COUNTRY_CODES = {
        "united states": "USA", "usa": "USA", "us": "USA", "america": "USA",
        "china": "CHN", "india": "IND", "brazil": "BRA", "russia": "RUS",
        "japan": "JPN", "germany": "DEU", "france": "FRA", "italy": "ITA",
        "united kingdom": "GBR", "uk": "GBR", "britain": "GBR", "england": "GBR",
        "canada": "CAN", "australia": "AUS", "spain": "ESP", "mexico": "MEX",
        "indonesia": "IDN", "south korea": "KOR", "korea": "KOR", "turkey": "TUR",
        "saudi arabia": "SAU", "netherlands": "NLD", "switzerland": "CHE",
        "poland": "POL", "sweden": "SWE", "belgium": "BEL", "argentina": "ARG",
        "norway": "NOR", "austria": "AUT", "nigeria": "NGA", "south africa": "ZAF",
        "thailand": "THA", "egypt": "EGY", "pakistan": "PAK", "bangladesh": "BGD",
        "vietnam": "VNM", "philippines": "PHL", "malaysia": "MYS", "singapore": "SGP",
        "ireland": "IRL", "israel": "ISR", "denmark": "DNK", "finland": "FIN",
        "portugal": "PRT", "czech republic": "CZE", "czechia": "CZE", "romania": "ROU",
        "new zealand": "NZL", "greece": "GRC", "chile": "CHL", "colombia": "COL",
        "peru": "PER", "ukraine": "UKR", "hungary": "HUN", "kenya": "KEN",
        "ethiopia": "ETH", "ghana": "GHA", "morocco": "MAR", "tanzania": "TZA",
        "iran": "IRN", "iraq": "IRQ", "afghanistan": "AFG", "sri lanka": "LKA",
        "nepal": "NPL", "myanmar": "MMR", "cambodia": "KHM", "laos": "LAO",
    }
    
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.session = requests.Session()
    
    def _get_country_code(self, country_name: str) -> str:
        """Convert country name to ISO3 code"""
        name_lower = country_name.strip().lower()
        # Check if it's already a code (3 letters)
        if len(name_lower) == 3 and name_lower.upper() in [v for v in self.COUNTRY_CODES.values()]:
            return name_lower.upper()
        # Look up in mapping
        return self.COUNTRY_CODES.get(name_lower, country_name.upper()[:3])
    
    def _make_request(self, endpoint: str, params: dict = None) -> dict:
        """Make request to World Bank API"""
        try:
            url = f"{self.BASE_URL}/{endpoint}"
            response = self.session.get(
                url,
                params=params,
                timeout=self.timeout,
                headers={"Accept": "application/json"}
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            return None
    
    def get_population_data(
        self,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> pd.DataFrame:
        """Fetch total population data"""
        return self._get_indicator_data(
            self.INDICATORS["population"],
            countries,
            start_year,
            end_year
        )
    
    def get_gdp_data(
        self,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> pd.DataFrame:
        """Fetch GDP data (current US$)"""
        return self._get_indicator_data(
            self.INDICATORS["gdp_current"],
            countries,
            start_year,
            end_year
        )
    
    def get_literacy_data(
        self,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> pd.DataFrame:
        """Fetch adult literacy rate data"""
        return self._get_indicator_data(
            self.INDICATORS["literacy_rate"],
            countries,
            start_year,
            end_year
        )
    
    def get_life_expectancy_data(
        self,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> pd.DataFrame:
        """Fetch life expectancy data"""
        return self._get_indicator_data(
            self.INDICATORS["life_expectancy"],
            countries,
            start_year,
            end_year
        )
    
    def get_development_indicators(
        self,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> pd.DataFrame:
        """Fetch multiple development indicators"""
        indicators = [
            self.INDICATORS["life_expectancy"],
            self.INDICATORS["literacy_rate"],
            self.INDICATORS["education_exp"],
            self.INDICATORS["health_exp"]
        ]
        
        data_frames = []
        for indicator in indicators:
            df = self._get_indicator_data(
                indicator,
                countries,
                start_year,
                end_year
            )
            if df is not None:
                data_frames.append(df)
        
        if data_frames:
            return pd.concat(data_frames, axis=0, ignore_index=True)
        return None
    
    def _get_indicator_data(
        self,
        indicator_code: str,
        countries: Optional[List[str]] = None,
        start_year: int = 2010,
        end_year: int = 2023
    ) -> Optional[pd.DataFrame]:
        """
        Generic method to fetch indicator data
        """
        try:
            # Get all countries if not specified
            if countries is None:
                countries_param = "all"
            else:
                # Convert country names to country codes
                country_codes = [self._get_country_code(c) for c in countries]
                countries_param = ";".join(country_codes)
            
            params = {
                "date": f"{start_year}:{end_year}",
                "format": "json",
                "per_page": 1000
            }
            
            endpoint = f"country/{countries_param}/indicator/{indicator_code}"
            response = self._make_request(endpoint, params)
            
            if response is None or len(response) < 2:
                return None
            
            data = response[1]
            if data is None:
                return None
            
            # Process data into DataFrame
            records = []
            for record in data:
                records.append({
                    "country": record.get("country", {}).get("value"),
                    "country_code": record.get("countryiso3code"),
                    "year": record.get("date"),
                    "value": record.get("value"),
                    "indicator": record.get("indicator", {}).get("value")
                })
            
            df = pd.DataFrame(records)
            
            # Clean data
            df["year"] = pd.to_numeric(df["year"], errors="coerce")
            df["value"] = pd.to_numeric(df["value"], errors="coerce")
            df = df.dropna(subset=["value"])
            df = df.sort_values(["country", "year"])
            
            return df if len(df) > 0 else None
        
        except Exception as e:
            logger.error(f"Error fetching indicator {indicator_code}: {str(e)}")
            return None
    
    def get_country_list(self) -> pd.DataFrame:
        """Fetch list of all available countries"""
        try:
            response = self._make_request("country", {"format": "json", "per_page": 500})
            
            if response is None or len(response) < 2:
                return None
            
            countries = response[1]
            records = []
            for country in countries:
                if country.get("capitalCity"):  # Filter out regions
                    records.append({
                        "name": country.get("name"),
                        "code": country.get("id"),
                        "region": country.get("region", {}).get("value")
                    })
            
            return pd.DataFrame(records)
        
        except Exception as e:
            logger.error(f"Error fetching country list: {str(e)}")
            return None
