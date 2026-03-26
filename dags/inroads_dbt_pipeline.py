from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Default settings for the pipeline
default_args = {
    'owner': 'data_engineering_team',
    'depends_on_past': False,
    'start_date': datetime(2026, 3, 20),
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'inroads_billing_analytics_daily',
    default_args=default_args,
    description='Daily ELT pipeline for CMS claims',
    schedule_interval='0 2 * * *', # Runs at 2:00 AM every day
    catchup=False
) as dag:

    # Task 1: Check if the raw data exists (Simulated Data Sensor)
    check_data_lake = BashOperator(
        task_id='check_data_lake_files',
        bash_command='ls /opt/airflow/dbt_project/data_lake/*.parquet'
    )

    # Task 2: Run the dbt pipeline
    run_dbt_models = BashOperator(
        task_id='run_dbt_build',
        # Navigates to the dbt project and runs the build command
        bash_command='cd /opt/airflow/dbt_project && dbt build'
    )

    # Define the execution order
    check_data_lake >> run_dbt_models