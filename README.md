# Dashboard de Vendas com Dash

Projeto criado para treinar o desenvolvimento de dashboards em Python usando Dash, Plotly e Dash Bootstrap Components. Ele consome o dataset `supermarket_sales.csv` e apresenta filtros interativos para explorar métricas como receita bruta e avaliações por cidade, gênero, forma de pagamento e linha de produto.

## Objetivo

- Experimentar a criação de layouts responsivos com `dash_bootstrap_components`.
- Praticar callbacks reativos que atualizam múltiplos gráficos com base em filtros do usuário.

## Pré-requisitos

1. Python 3.12+
2. Ambiente virtual (recomendado) em `venv/`.
3. Dependências instaladas: `dash`, `dash-bootstrap-components`, `plotly`, `pandas`, `numpy`.

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # ou instalar os pacotes manualmente
```

## Como executar

```bash
source venv/bin/activate
python index.py
```

O servidor iniciará em `http://127.0.0.1:8050/`.

## Estrutura

- `index.py`: aplicação Dash com layout, callbacks e geração dos gráficos.
- `supermarket_sales.csv`: base de dados utilizada para alimentar o dashboard.
- `venv/`: ambiente virtual (ignorado no Git).

## Captura de tela

Adicione a imagem final do dashboard nesta seção:

```
![Dashboard de Vendas](dashboard_vendas.png)
```
