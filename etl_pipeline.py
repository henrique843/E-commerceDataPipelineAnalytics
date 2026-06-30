import pandas as pd
from sqlalchemy import create_engine

# ==========================================
# 1. CONFIGURAÇÕES DO BANCO DE DADOS
# Ajuste as credenciais para o seu PostgreSQL local
# ==========================================
DB_USER = 'postgres'
DB_PASS = 'admin'
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'ecommerce_bi'

# Cria a engine de conexão
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')


def extrair_e_limpar_dados():
    print("[1/3] Extraindo dados dos arquivos CSV...")
    df_orders = pd.read_csv('data/olist_orders_dataset.csv')
    df_items = pd.read_csv('data/olist_order_items_dataset.csv')

    print("[2/3] Transformando e limpando os dados...")
    # Convertendo colunas de string para datetime (crucial para análises de BI)
    date_columns = [
        'order_purchase_timestamp',
        'order_approved_at',
        'order_delivered_carrier_date',
        'order_delivered_customer_date',
        'order_estimated_delivery_date'
    ]

    for col in date_columns:
        df_orders[col] = pd.to_datetime(df_orders[col])

    # Filtrando apenas pedidos que foram de fato entregues (Status = 'delivered')
    df_orders_limpo = df_orders[df_orders['order_status'] == 'delivered'].copy()

    return df_orders_limpo, df_itemsyjava - version


def carregar_no_banco(df_orders, df_items):
    print("[3/3] Carregando dados limpos no PostgreSQL...")

    # Envia os dataframes direto para o banco. O if_exists='replace' recria a tabela se ela existir.
    df_orders.to_sql('dim_pedidos', engine, if_exists='replace', index=False)
    df_items.to_sql('fato_itens', engine, if_exists='replace', index=False)

    print("Sucesso! Pipeline concluído. Os dados estão prontos para o BI.")


if __name__ == "__main__":
    try:
        ordens, itens = extrair_e_limpar_dados()
        carregar_no_banco(ordens, itens)
    except Exception as e:
        print(f"Erro na execução do pipeline: {e}")