"""
Example Airflow DAG that shows the complex DAG structure.
"""

from __future__ import annotations

import pendulum

from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import DAG, chain
import random

with DAG(
    dag_id="dags_python_operator",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2026, 2, 3, tz="Asia/Seoul"),
    catchup=False,
) as dag:

    def select_hello():
        hello = ["hello", "world"]
        rand_int = random.randint(0, 1)
        print(hello[rand_int])

    py_t1 = PythonOperator(task_id="py_t1", python_callable=select_hello)

    py_t1
