import pandas as pd
from sqlalchemy import create_engine

def load_to_sqlite(df: pd.DataFrame, db_path: str, table_name: str):
    """Carrega o DataFrame em uma tabela de um banco de dados SQLite."""
    print(f"Carregando dados na tabela '{table_name}' do banco '{db_path}'...")
    
    engine = create_engine(f'sqlite:///{db_path}')
    
    try:
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        
        print(f"Dados carregados com sucesso. {len(df)} linhas inseridas.")
    except Exception as e:
        print(f"Erro ao carregar dados no SQLite: {e}")

def load_to_markdown(df: pd.DataFrame, output_path: str):
    """Salva uma amostra (head) do DataFrame em um arquivo Markdown."""
    print(f"Salvando amostra (head) em {output_path}...")
    
    df_head = df.head()
    
    markdown_table = df_head.to_markdown(index=False)
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_table)
        print("Amostra em Markdown salva com sucesso.")
    except Exception as e:
        print(f"Erro ao salvar amostra em Markdown: {e}")