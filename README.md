E-commerce Data Pipeline & Analytics
Este repositório contém a implementação de um pipeline de ETL (Extract, Transform, Load) projetado para processar dados de e-commerce, com foco em integridade de dados e preparação para análise de BI.

Arquitetura do Projeto
O sistema foi estruturado para automatizar a ingestão de dados brutos e disponibilizá-los para consultas estruturadas.

Pipeline ETL: Desenvolvido em Python utilizando Pandas para limpeza e tratamento de dados, garantindo que colunas de data/hora estejam no formato correto para análise temporal.

Armazenamento: Os dados tratados são carregados diretamente em um banco de dados PostgreSQL, utilizando SQLAlchemy para garantir a persistência estruturada.

Visualização: A camada de BI é servida pelo Metabase, conectado via servidor local para exploração de dados e criação de dashboards executivos.

Funcionalidades Técnicas
Processamento de Dados: Filtro automático de pedidos com status 'delivered' e conversão de strings para objetos de data/hora (datetime) para viabilizar cálculos de tendência.

Integridade: Utilização de tabelas dimensionais (dim_pedidos) e fatos (fato_itens) para otimização de consultas analíticas.

Automatização: Pipeline configurado para recriar tabelas dinamicamente caso necessário (if_exists='replace'), permitindo iterações rápidas de desenvolvimento.

Como Executar
Ambiente: Certifique-se de possuir Python 3.14+ e o PostgreSQL instalado e configurado.

Configuração: O arquivo etl_pipeline.py gerencia a carga. Configure a variável de ambiente DB_PASS com a credencial do seu servidor PostgreSQL local.

Pipeline: Execute o script para extrair os arquivos .csv e popular o banco ecommerce_bi.

BI: Inicie o Metabase via terminal (java -jar metabase.jar) e aponte para localhost:5432 utilizando o banco ecommerce_bi.
