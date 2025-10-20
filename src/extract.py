import pandas as pd
import requests

def extract_orders_csv(file_path: str) -> pd.DataFrame:
    """Extrai dados de pedidos de um arquivo CSV."""
    print("Extraindo pedidos...")
    return pd.read_csv(file_path)

def extract_customers_json(file_path: str) -> pd.DataFrame:
    """Extrai dados de clientes de um arquivo JSON."""
    print("Extraindo clientes...")
    return pd.read_json(file_path)

def extract_exchange_rate_api() -> float:
    """Extrai a taxa de câmbio BRL para USD de uma API pública."""
    print("Extraindo taxa de câmbio BRL-USD...")
    try:
        response = requests.get("https://api.exchangerate-api.com/v4/latest/BRL")
        response.raise_for_status()
        data = response.json()
        usd_rate = data['rates']['USD']
        print(f"Taxa USD: {usd_rate}")
        return usd_rate
    except requests.RequestException as e:
        print(f"Erro ao buscar API de câmbio: {e}")
        # Retorna um valor padrão em caso de falha
        return 0.20 # Valor padrão (ex: 1 BRL = 0.20 USD)