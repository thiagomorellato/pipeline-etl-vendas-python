# Projeto: Mini-Pipeline de ETL de Vendas

Este projeto demonstra um pipeline de ETL (Extract, Transform, Load) completo em Python, processando dados de vendas de um e-commerce fictício.

## Objetivo

Consolidar dados de pedidos (de um arquivo `.csv`) e clientes (de um arquivo `.json`), limpá-los, enriquecê-los com uma taxa de câmbio (via API) e, por fim, carregá-los em um banco de dados SQLite para análise.

## Ferramentas Utilizadas

* **Python 3.10+**
* **Pandas:** Para manipulação e transformação dos dados.
* **Requests:** Para extração de dados da API de câmbio.
* **SQLAlchemy:** Para carregar os dados no banco SQLite.

## Estrutura do Projeto

O projeto é dividido em módulos, separando cada etapa do processo de ETL:

```text
projeto_etl_vendas/
├── data_source/        # Dados brutos (Extract)
│   ├── orders.csv
│   └── customers.json
├── output/             # Saída do pipeline (Load)
│   ├── vendas_consolidadas.db
│   └── relatório_amostra.md
├── src/                # Código fonte do pipeline
│   ├── __init__.py
│   ├── extract.py      # Funções de extração
│   ├── transform.py    # Funções de transformação
│   ├── load.py         # Funções de carregamento
│   └── pipeline.py     # Orquestrador principal
├── requirements.txt
└── README.md
```
## Processo de ETL

O pipeline é orquestrado pelo `src/pipeline.py` e segue 3 etapas:

### 1. Extract (`src/extract.py`)

* **Pedidos:** Lê o arquivo `data_source/orders.csv` para um DataFrame.
* **Clientes:** Lê o arquivo `data_source/customers.json` para um DataFrame.
* **Câmbio:** Busca a cotação BRL -> USD da API pública `exchangerate-api.com`.

### 2. Transform (`src/transform.py`)

* **Limpeza:** Remove linhas com dados críticos nulos (como `product` ou `order_date`) e trata datas inválidas.
* **Junção:** Faz um "merge" (left join) entre os dados de pedidos e clientes usando a chave `customer_id`.
* **Enriquecimento:**
    * Cria a coluna `price_usd` usando a taxa de câmbio da API.
    * Calcula a idade do cliente (`customer_age_at_order`) no momento da compra.
* **Seleção:** Renomeia e seleciona as colunas finais para o relatório.

### 3. Load (`src/load.py`)

* **Banco de Dados:** Carrega o DataFrame transformado em uma tabela chamada `relatorio_vendas` dentro do banco de dados SQLite `output/vendas_consolidadas.db`.
* **Amostra:** Salva as 5 primeiras linhas do resultado em um arquivo (`output/relatório_amostra.md`) para fácil visualização aqui no README.

---

## 🚀 Exemplo de Saída (Dados Transformados)

Após o pipeline rodar, a tabela final no banco de dados (`relatorio_vendas`) fica com a seguinte estrutura (amostra de 5 linhas):

| order_id | order_date | product | quantity | price_brl | price_usd | customer_id | customer_name | customer_state | customer_age_at_order |
|---:|:---|:---|---:|---:|---:|---:|:---|:---|---:|
| 1001 | 2024-01-15 00:00:00 | Notebook | 1 | 4500.5 | 828.092 | 1 | Alice | SP | 33 |
| 1002 | 2024-01-17 00:00:00 | Mouse | 2 | 150 | 27.6 | 2 | Bob | RJ | 38 |
| 1003 | 2024-01-20 00:00:00 | Teclado | 1 | 300.25 | 55.246 | 1 | Alice | SP | 33 |
| 1004 | 2024-02-01 00:00:00 | Monitor | 1 | 1200 | 220.8 | 3 | Charlie | MG | 23 |
| 1005 | 2024-02-05 00:00:00 | Mouse | 1 | 150 | 27.6 | 2 | Bob | RJ | 38 |

*(Nota: Os valores de `price_usd` podem variar ligeiramente dependendo da cotação do dia em que o pipeline for executado.)*

---

## Como Executar

1.  Clone este repositório:
    ```bash
    git clone [URL-DO-SEU-REPO-AQUI]
    cd projeto_etl_vendas
    ```

2.  (Recomendado) Crie e ative um ambiente virtual:
    ```bash
    py -m venv venv
    .\venv\Scripts\activate
    ```

3.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

4.  Execute o pipeline:
    ```bash
    py -m src.pipeline
    ```
    *(É importante usar o `-m` para que os imports relativos (ex: `from .extract import ...`) funcionem corretamente a partir da pasta raiz.)*

5.  **Verifique o resultado:**
    Um novo arquivo `output/vendas_consolidadas.db` será criado, assim como o `output/relatório_amostra.md`. Você pode inspecionar o banco de dados usando um visualizador de SQLite (como o DB Browser for SQLite ou a extensão do VS Code).
