from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello_world():
    print("Hello, World!")

with DAG(
    dag_id="hello_world",
    start_date=datetime(datetime.now()),
    schedule_interval="@daily",
    catchup=False

)  as dag:
    hello_task = PythonOperator(
        task_id="hello_task",
        python_callable=hello_world
    )  