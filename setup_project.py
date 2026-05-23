import os

# =========================================
# PROJECT STRUCTURE
# =========================================

folders = [

    "data/raw/new_loan_events",
    "data/processed",
    "data/predictions/submissions",

    "notebooks",

    "ml_pipeline/preprocessing",
    "ml_pipeline/training",
    "ml_pipeline/inference",
    "ml_pipeline/evaluation",
    "ml_pipeline/utils",

    "models/registry",

    "api/routes",
    "api/schemas",
    "api/services",
    "api/middleware",

    "airflow/dags",
    "airflow/logs",
    "airflow/plugins",

    "kafka/producer",
    "kafka/consumer",
    "kafka/topics",
    "kafka/configs",

    "frontend/borrower-portal/src",
    "frontend/borrower-portal/public",

    "frontend/loan-officer-dashboard/src",
    "frontend/loan-officer-dashboard/public",

    "database/schemas",
    "database/migrations",

    "monitoring/mlflow",
    "monitoring/prometheus",
    "monitoring/grafana",
    "monitoring/logs",

    "deployment/kubernetes",
    "deployment/nginx",
    "deployment/aws",

    "tests"
]

# =========================================
# CREATE FOLDERS
# =========================================

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# =========================================
# CREATE EMPTY FILES
# =========================================

files = {

    "README.md": "# Loan Default AI Platform",

    ".env": "",

    "requirements.txt": """pandas
numpy
scikit-learn
xgboost
lightgbm
catboost
fastapi
uvicorn
kafka-python
apache-airflow
joblib
shap
mlflow
""",

    "docker-compose.yml": """
version: '3.9'
services:
  api:
    build: .
    ports:
      - "8000:8000"
""",

    "kafka-kraft-compose.yml": """
version: '3.9'

services:
  kafka:
    image: bitnami/kafka:latest
    container_name: kafka-kraft

    ports:
      - "9092:9092"

    environment:
      - KAFKA_ENABLE_KRAFT=yes
      - KAFKA_CFG_PROCESS_ROLES=broker,controller
      - KAFKA_CFG_NODE_ID=1
      - KAFKA_CFG_CONTROLLER_LISTENER_NAMES=CONTROLLER
      - KAFKA_CFG_LISTENERS=PLAINTEXT://:9092,CONTROLLER://:9093
      - KAFKA_CFG_ADVERTISED_LISTENERS=PLAINTEXT://localhost:9092
      - KAFKA_CFG_LISTENER_SECURITY_PROTOCOL_MAP=CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT
      - KAFKA_CFG_CONTROLLER_QUORUM_VOTERS=1@kafka:9093
      - ALLOW_PLAINTEXT_LISTENER=yes

    volumes:
      - kafka_data:/bitnami/kafka

volumes:
  kafka_data:
""",

    "airflow-compose.yml": """
version: '3'

services:

  postgres:
    image: postgres:13
    environment:
      POSTGRES_USER: airflow
      POSTGRES_PASSWORD: airflow
      POSTGRES_DB: airflow

  airflow-webserver:
    image: apache/airflow:2.9.1
    depends_on:
      - postgres
    ports:
      - "8080:8080"

  airflow-scheduler:
    image: apache/airflow:2.9.1
    depends_on:
      - postgres
""",

    "api/app.py": """
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Loan Default AI Platform Running"}
""",

    "api/services/kafka_producer.py": """
from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def send_loan_application(data):
    producer.send('loan-applications', data)
    producer.flush()
""",

    "api/services/kafka_consumer.py": """
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'loan-applications',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for message in consumer:
    print(message.value)
""",

    "airflow/dags/retraining_dag.py": """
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
""",

    "ml_pipeline/training/retrain_pipeline.py": """
print('Retraining pipeline initialized')
"""
}

# =========================================
# WRITE FILES
# =========================================

for filepath, content in files.items():

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

print("===================================")
print("PROJECT STRUCTURE CREATED SUCCESSFULLY")
print("===================================")