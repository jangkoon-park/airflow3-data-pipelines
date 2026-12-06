import pendulum

from airflow.sdk import DAG
from airflow.providers.amazon.aws.operators.s3 import S3CopyObjectOperator


with DAG(
    dag_id="chapter08_s3_copy_lab",
    start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
    schedule=None,
    catchup=False,
    tags=["chapter08", "s3", "lab"],
) as dag:

    copy_sample_file = S3CopyObjectOperator(
        task_id="copy_sample_file",
        source_bucket_name="lab-source",
        source_bucket_key="sample.json",
        dest_bucket_name="lab-dest",
        dest_bucket_key="sample.json",
        aws_conn_id="locals3",
    )
