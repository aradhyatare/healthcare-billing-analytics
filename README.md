# 🏥 Healthcare Billing Analytics | Modern Data Stack

A production-grade, end-to-end data engineering pipeline bringing the **Modern Data Stack (MDS)** to healthcare analytics. This project transforms raw, chaotic billing data into executive-ready insights using a strict **Medallion Architecture** powered by **dbt**, **DuckDB**, and **Apache Superset**.

## 🚀 The Challenge & Solution
Healthcare payer data is notoriously messy. This project simulates a real-world environment by processing **100,000+ mock insurance claims**, enforcing strict data quality via a **Dead Letter Queue (DLQ)**, and visualizing provider performance KPIs. It proves that enterprise-grade data governance and blazing-fast analytics can be run entirely in a containerized, local environment.

## 🛠️ The Tech Stack
- 🦆 **Database:** DuckDB (High-performance, in-process OLAP)
- 🛠️ **Transformation:** dbt (data build tool)
- 📊 **BI & Visualization:** Apache Superset
- 🐳 **Infrastructure:** Docker & Docker Compose
- 🐍 **Data Generation:** Python

## 🏗️ Architectural Highlights
- 🥇 **Medallion Logic:** A clean-room approach moving data through Staging (Bronze), Intermediate (Silver), and Marts (Gold) layers.
- ⚙️ **Dynamic Jinja Macros:** DRY principles applied to SQL! Custom macros dynamically pivot claim statuses (`Paid`, `Denied`, `Pending`) for seamless downstream reporting.
- 🛡️ **Automated Governance:** Built-in quarantine logic (DLQ) immediately catches and isolates records with impossible financial metrics (e.g., Allowed Amount > Billed Amount).
- 🧱 **Bulletproof Infrastructure:** Fully containerized as Infrastructure-as-Code with version-pinned images to eliminate dependency hell.

## 🚦 Quick Start Guide

### Prerequisites
- Docker & Docker Compose
- Python 3.9+

### Spin It Up
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/aradhyatare/healthcare-billing-analytics.git](https://github.com/aradhyatare/healthcare-billing-analytics.git)
   cd healthcare-billing-analytics
Launch the containerized stack:

Bash
docker-compose up -d --build
Initialize the Superset BI environment:

Bash
docker-compose exec superset superset db upgrade
docker-compose exec superset superset fab create-admin --username admin --firstname Admin --lastname User --email admin@superset.com --password admin
docker-compose exec superset superset init
Access the Dashboard: Navigate to http://localhost:8088 on your local machine and connect to the DuckDB URI: duckdb:////app/data/inroads_data.duckdb

📊 The Business Payoff: Insights & Visualizations
We didn't just build a pipeline; we built actionable intelligence. Check out the exported BI dashboard and the underlying business-logic queries used to generate our executive scorecards.

📄 View the Dashboard Export (PDF): See the visualizations for top provider revenue, specialty denial rates, and claim status distribution.

💻 View the Analytical SQL: Dive into the exact DuckDB SQL dialects used to query the agg_provider_billing Medallion mart, complete with business logic documentation.

🎯 Key KPIs Tracked:
Provider Yield Rates: The exact percentage of billed revenue successfully collected.

Specialty Denial Trends: Pinpointing which medical specialties face the highest audit and denial risks.