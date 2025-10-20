from .extract import extract_orders_csv, extract_customers_json, extract_exchange_rate_api
from .transform import transform_data
from .load import load_to_sqlite, load_to_markdown

# Define os caminhos dos arquivos
ORDERS_PATH = 'data_source/orders.csv'
CUSTOMERS_PATH = 'data_source/customers.json'
DB_PATH = 'output/vendas_consolidadas.db'
TABLE_NAME = 'relatorio_vendas'
MD_PATH = 'output/relatório_amostra.md'

def run_pipeline():
    """Executa o pipeline completo de ETL."""
    print("--- INICIANDO PIPELINE DE ETL DE VENDAS ---")
    
    # 1. EXTRACT
    orders_df = extract_orders_csv(ORDERS_PATH)
    customers_df = extract_customers_json(CUSTOMERS_PATH)
    usd_rate = extract_exchange_rate_api()
    
    # 2. TRANSFORM
    if orders_df.empty or customers_df.empty:
        print("Erro: Dados de origem não puderam ser extraídos. Pipeline interrompido.")
        return
        
    df_transformed = transform_data(orders_df, customers_df, usd_rate)
    
    # 3. LOAD
    load_to_sqlite(df_transformed, DB_PATH, TABLE_NAME)
    load_to_markdown(df_transformed, MD_PATH)
    
    print("--- PIPELINE CONCLUÍDO COM SUCESSO ---")
    print(f"Relatório final salvo em: {DB_PATH}, tabela: {TABLE_NAME}")

if __name__ == "__main__":
    run_pipeline()