from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.standard.operators.empty import EmptyOperator

# Marker DAG for APC-2329: the dag_id shows which commit git-sync served.
with DAG(dag_id="rev_marker_v2", start_date=datetime(2025, 1, 1), schedule=None, catchup=False, tags=["apc-2329"]):
    EmptyOperator(task_id="noop")
