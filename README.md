# Healthcare Billing Analytics Pipeline (Modern Data Stack)

An end-to-end data engineering pipeline demonstrating a **Medallion Architecture** (Staging -> Intermediate -> Marts) built with **dbt**, **DuckDB**, and **Apache Superset**.

## 🚀 Overview
This project simulates a real-world healthcare payer analytics environment. It processes **100,000+ mock insurance claims**, handles data quality via a **Dead Letter Queue (DLQ)**, and visualizes provider performance KPIs.

## 🛠️ Technical Stack
- **Transformation:** dbt (data build tool)
- **Database:** DuckDB (In-process OLAP)
- **Visualization:** Apache Superset
- **Orchestration & Env:** Docker & Docker Compose
- **Language:** Python (Data Generation & Mocking)

## 🏗️ Architecture Features
- **Medallion Logic:** Three-layer transformation logic ensuring data clean-room standards.
- **Dynamic Macros:** Custom Jinja macros to pivot claim statuses (`Paid`, `Denied`, `Pending`) dynamically.
- **Infrastructure as Code:** Fully containerized environment with version-pinned images to ensure zero dependency conflicts.
- **Data Governance:** Automated quarantine logic to catch and log records with invalid financial metrics (e.g., Allowed > Billed).

## 🚦 Getting Started

### Prerequisites
- Docker & Docker Compose
- Python 3.9+

### Execution
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/your-username/healthcare-billing-analytics.git](https://github.com/your-username/healthcare-billing-analytics.git)
   cd healthcare-billing-analytics


Spin up the stack:
docker-compose up -d --build

Initialize Superset:

docker-compose exec superset superset db upgrade
docker-compose exec superset superset fab create-admin --username admin --firstname Admin --lastname User --email admin@superset.com --password admin
docker-compose exec superset superset init


Access the Dashboard: Navigate to http://localhost:8088 and connect to the DuckDB URI: duckdb:////app/data/inroads_data.duckdb


## 📊 Sample Insights & Visualizations

We have exported the resulting Superset dashboard and the business-logic queries used to generate the KPI scorecards.

- 📄 **[View the Dashboard Export (PDF)](docs/superset_dashboard_export.pdf)**: Visualizes top provider revenue, specialty denial rates, and claim status distribution.
- 💻 **[View the SQL Queries](dashboard_queries.sql)**: Contains the exact DuckDB SQL dialects used to query the `agg_provider_billing` Medallion mart, complete with business logic documentation.

### Key Metrics Tracked:
- **Provider Yield Rates:** Percentage of billed revenue successfully collected.
- **Specialty Denial Trends:** Identifying which medical specialties face the highest audit risks.