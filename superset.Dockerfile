FROM apache/superset:3.1.0

USER root

# In version 3.1.0, standard pip installs directly to the correct environment
RUN pip install duckdb==0.9.2 duckdb-engine==0.9.2

USER superset