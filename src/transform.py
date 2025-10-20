import pandas as pd
from datetime import datetime

def transform_data(orders: pd.DataFrame, customers: pd.DataFrame, exchange_rate: float) -> pd.DataFrame:
    """Aplica todas as transformações nos dados."""
    print("Iniciando transformações...")

    # --- LIMPEZA (T1) ---
    
    # 1. Tratar datas inválidas (converte para NaT - Not a Time)
    orders['order_date'] = pd.to_datetime(orders['order_date'], errors='coerce')

    # 2. Remover linhas onde a data ou o produto são nulos
    orders.dropna(subset=['order_date', 'product'], inplace=True)
    
    # --- JUNÇÃO (T2) ---
    
    # 3. Juntar pedidos e clientes (equiv. a "JOIN" em SQL)
    df_merged = pd.merge(orders, customers, on='customer_id', how='left')
    
    # --- ENRIQUECIMENTO (T3) ---

    # 4. Converter BRL para USD
    df_merged['price_usd'] = df_merged['price_brl'] * exchange_rate

    # 5. Calcular idade do cliente na data da compra
    df_merged['birth_date'] = pd.to_datetime(df_merged['birth_date'], errors='coerce')
    
    def calculate_age(row):
        # Verifica se as datas são válidas (não NaT)
        if pd.isna(row['order_date']) or pd.isna(row['birth_date']):
            return None
        # Calcula a idade
        age = row['order_date'].year - row['birth_date'].year
        # Ajusta se o aniversário ainda não ocorreu no ano da compra
        if (row['order_date'].month, row['order_date'].day) < (row['birth_date'].month, row['birth_date'].day):
            age -= 1
        return age

    df_merged['customer_age_at_order'] = df_merged.apply(calculate_age, axis=1)

    # --- SELEÇÃO DE COLUNAS (T4) ---
    
    # 6. Selecionar e renomear colunas para o relatório final
    df_final = df_merged[[
        'order_id', 'order_date', 'product', 'quantity', 'price_brl', 'price_usd', 
        'customer_id', 'name', 'state', 'customer_age_at_order'
    ]]
    
    df_final = df_final.rename(columns={'name': 'customer_name', 'state': 'customer_state'})
    
    print("Transformação concluída.")
    return df_final