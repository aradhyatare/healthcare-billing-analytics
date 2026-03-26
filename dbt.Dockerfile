FROM python:3.9-slim

# Force dbt to use the exact same DuckDB version as Superset
RUN pip install --no-cache-dir dbt-duckdb duckdb==0.9.2

WORKDIR /usr/app
COPY . .

CMD ["dbt", "build", "--profiles-dir", "."]