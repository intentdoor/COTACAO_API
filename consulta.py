import requests 
import os
import dotenv
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get('API_KEY')

url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    
    rates = data.get("conversion_rates", {})


    print("Cotação do Dólar (USD):")
    print(f"- Real Brasileiro (BRL): {rates.get('BRL')}")
    print(f"- Euro (EUR): {rates.get('EUR')}")
    print(f"- Libra Esterlina (GBP): {rates.get('GBP')}")
    print(f"- Peso Argentino (ARS): {rates.get('ARS')}")
else:
    print(f"Erro ao consultar a API. Status: {response.status_code}")
