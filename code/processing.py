import pandas as pd
import requests




class FinanceProcessor:

    def __init__(self):

        self.api_url = "https://economia.awesomeapi.com.br/last/"

    def get_exchange_rates(self, currencies):

        api_pairs = [f"{c}-BRL" for c in currencies if c != "BRL"]
        
        if not api_pairs:
            return {}

        url_params = ",".join(api_pairs)
        
        try:
            response = requests.get(f"{self.api_url}{url_params}", timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"[ERROR] Rate fetch failed: {e}")
            return {}


    def process_data(self, file_path):

        df = pd.read_csv(file_path)
        df['date'] = pd.to_datetime(df['date'])
        
        unique_currencies = df['currency'].unique()
        rates = self.get_exchange_rates(unique_currencies)

        def convert_row_to_brl(row):

            if row['currency'] == 'BRL':
                return float(row['original_value'])
            
            rate_key = f"{row['currency']}BRL"
            
            if rates and rate_key in rates:
                ask_price = float(rates[rate_key]['ask'])
                return round(row['original_value'] * ask_price, 2)
            
            return None

        df['value_brl'] = df.apply(convert_row_to_brl, axis=1)
        return df