# airquality-rio

Pipeline ETL de qualidade do ar no Rio de Janeiro usando a API do OpenAQ.

## O que faz

Coleta dados de 20 estações de monitoramento do Rio, transforma e armazena em PostgreSQL.

## Stack

- Python + uv
- Requests + Pandas
- SQLAlchemy + PostgreSQL
- Streamlit (dashboard em desenvolvimento)

## Como rodar

1. Clone o repositório
2. Instale as dependências com `uv sync`
3. Crie um `.env` baseado no `.env.example`
4. Rode o pipeline: `uv run python main.py`

## Estrutura

```
airquality-rio/
├── src/
│   ├── extract.py    # Coleta dados da API OpenAQ
│   ├── transform.py  # Limpa e organiza os dados
│   ├── load.py       # Salva no PostgreSQL
└── main.py           # Orquestra o pipeline
```