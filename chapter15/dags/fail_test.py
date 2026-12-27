import os

from airflow.providers.smtp.notifications.smtp import SmtpNotifier
from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import DAG

EMAIL = os.environ.get("ALERT_EMAIL", "")


def _fail():
    raise RuntimeError("monitoring test")


with DAG(dag_id="fail_test", schedule=None):
    PythonOperator(
        task_id="always_fail",
        python_callable=_fail,
        on_failure_callback=SmtpNotifier(
            from_email=EMAIL,
            to=EMAIL,
            subject="[Airflow] {{ ti.dag_id }}.{{ ti.task_id }} failed",
            html_content="DAG: {{ ti.dag_id }}<br>Task: {{ ti.task_id }}<br>Run: {{ run_id }}",
        ),
    )
