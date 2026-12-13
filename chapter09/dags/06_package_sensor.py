from datetime import datetime, timedelta

from airflow.sdk import DAG
from airflow.timetables.interval import CronDataIntervalTimetable
from airflow_movielens.operators import MovielensFetchRatingsOperator
from airflow_movielens.triggers import MovielensSensorAsync

with DAG(
    dag_id="06_package_sensor",
    description="Fetches ratings from the Movielens API, with a deferrable custom sensor.",
    start_date=datetime(2023, 7, 21),
    end_date=datetime(2023, 7, 30),
    schedule=CronDataIntervalTimetable("@daily", "UTC"),
    catchup=True
):
    wait_for_ratings = MovielensSensorAsync(
        task_id="wait_for_ratings",
        conn_id="movielens",
        start_date="{{data_interval_start | ds}}",
        end_date="{{data_interval_end | ds}}",
        execution_timeout= timedelta(seconds=60),
    )

    fetch_ratings = MovielensFetchRatingsOperator(
        task_id="fetch_ratings",
        conn_id="movielens",
        start_date="{{data_interval_start | ds}}",
        end_date="{{data_interval_end | ds}}",
        output_path="/data/package_sensor/{{data_interval_start | ds}}.json",
    )

    wait_for_ratings >> fetch_ratings
