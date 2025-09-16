# 📊 Crypto ETL Pipeline

An **end-to-end data pipeline** for cryptocurrency analytics, built with **Apache Airflow, dbt, Postgres, and Docker**.  

The pipeline extracts crypto prices from the **CoinGecko API**, loads them into **Postgres** as raw data, and applies transformations & tests using **dbt**.  

---

## 🔹 Architecture

```mermaid
flowchart LR
    A[CoinGecko API] --> B[Airflow Extract Task]
    B --> C[Raw CSV in data/]
    C --> D[Airflow Load Task]
    D --> E[(Postgres: raw schema)]
    E --> F[dbt Transformations]
    F --> G[(Postgres: staging/analytics schema)]
```
## 🔹 Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres-336791?logo=postgresql&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-FF694B?logo=dbt&logoColor=white)
![Airflow](https://img.shields.io/badge/Airflow-017CEE?logo=apacheairflow&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

| Tool           | Purpose                        |
|----------------|--------------------------------|
| Python         | API extraction & ETL logic     |
| Pandas         | Data wrangling in Python       |
| Postgres       | Data warehouse / storage       |
| dbt            | Transformations & testing      |
| Apache Airflow | Orchestration & scheduling     |
| Docker Compose | Containerization & deployment  |

## 🔹 Features

✅ Extracts real crypto data from CoinGecko API<br>
✅ Loads raw data into Postgres (raw.crypto_prices)<br>
✅ dbt staging model (stg_crypto_prices) cleans the data<br>
✅ dbt tests ensure data quality (non-null, valid ranges)<br>
✅ Fully orchestrated in Airflow DAG (crypto_pipeline_dag)<br>
✅ Easily extensible (add more coins, monitoring, Slack alerts, etc.)<br>

## 🔹 Setup & Run
1. Clone the repo
```mermaid
git clone https://github.com/JerryVT/crypto-etl-pipeline.git
cd crypto-etl-pipeline
```

2. Create .env
```mermaid

COINGECKO_DEMO_API_KEY =<coingecko_demo_api_key>
POSTGRES_USER=<username>
POSTGRES_PASSWORD=<password>
POSTGRES_DB=crypto_db
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

AIRFLOW_ADMIN_USER=<username>
AIRFLOW_ADMIN_PASSWORD=<password>
AIRFLOW_ADMIN_EMAIL=<email>
RAW_POSTGRESDB_TABLE_NAME=raw.crypto_prices

```

3. Start Services
```mermaid

docker-compose up --build

```

* Airflow UI → http://localhost:8080

* Postgres → port 5433 on host


4. Initialize dbt (first time only)
```mermaid

docker exec -it airflow bash
cd /opt/airflow/dbt_project
dbt debug

```

5. Trigger the pipeline
From readme Airflow UI → run `crypto_pipeline_dag`.
