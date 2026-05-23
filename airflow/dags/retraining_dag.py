
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def retrain_model():
    print('Retraining model...')

with DAG(
    dag_id='loan_model_retraining',
    start_date=datetime(2025,1,1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    retrain_task = PythonOperator(
        task_id='retrain_model',
        python_callable=retrain_model
    )
