# Airflow 3 Data Pipelines

Hands-on Apache Airflow 3 pipelines on AWS EC2 (Ubuntu) with Docker Compose, following *Data Pipelines with Apache Airflow* (2nd ed.).

## Chapters
| Chapter | Topic | What I did |
|---|---|---|
| 02 | Anatomy of an Airflow DAG | Rocket-launch DAG, explicit vs context-manager DAG, catchup scheduling, failure & partial re-run (Clear), DAG versioning (v1→v2) |
| 03 | Time-based scheduling | Trigger vs data-interval timetables (cron, Delta), catchup default (False) in Airflow 3, simulated failure to compare non-atomic vs atomic tasks, idempotent re-run via Clear |
| 04 | Asset-aware scheduling | Producer/consumer DAGs linked by asset URI, passing the data date via event extra (Metadata), skip updates with AirflowSkipException, multi-asset (AND) consumer, custom AssetOrTimeSchedule DAG comparing time-based vs asset-triggered runs |
| 05 | Templating tasks using the Airflow context | Jinja templating in BashOperator / PythonOperator verified via Rendered Template (UI) and `airflow tasks render` (CLI), Wikimedia pageview pipeline (download → extract → INSERT into Postgres), worker-local /tmp limitation, idempotent re-run with UNIQUE + ON CONFLICT DO NOTHING (5 rows, 0 duplicates) |
| 06 | Defining dependencies between tasks | Fan-out/fan-in, branching inside a task vs BranchPythonOperator with none_failed join, LatestOnlyOperator / AirflowSkipException, trigger-rule lab (forced failure, all_done cleanup, one_failed alert), XCom push/pull/template/return_value, Taskflow API (@task, @dag, mixed operators) |
| 07 | Triggering workflows with external input | FileSensor / PythonSensor (glob generator bug fixed in lab), sensor deadlock with catchup, reschedule mode, DAG run conf via CLI, REST API trigger on /api/v2 with token, Kafka MessageQueueTrigger → AssetWatcher → Asset-scheduled DAG (empty messages also trigger runs) |
| 08 | Communicating with external systems | S3CopyObjectOperator on local S3 (Silo), SageMaker DAG & Chalice API read-through (not run, cost), custom PostgresToS3Operator (Postgres → CSV → S3), DockerOperator numbercruncher (docker.sock GID fix, pandas dtype fix, data_interval vs data date debugging) |
| 09 | Extending Airflow with custom operators and sensors | Custom Hook / Operator / Sensor, deferrable sensor with a custom Trigger (data present → event → success; data missing → 30s re-check → 60s timeout → failed), packaged as `airflow_movielens` and verified in Triggerer/Worker/DAG Processor, book bugs fixed (`found_records = True`, `check_interval`, `apply_defaults`), Airflow 3 Triggerer crash fixed (`to_thread` + connection lookup → `hook.get_conn()` first) |
| 12 | Best practices | Dynamic Task Mapping: mapped task count follows the API response (9 -> 9, 10 -> 10), confirmed in the metadata DB |
| 13 | NYC taxi vs Citi Bike project | API + file server -> MinIO -> pandas -> Postgres -> web page every 15 minutes, idempotent load verified by re-run, fixed taxi zone zip path and MinIO image |
| 14 | RAG with Airflow and Weaviate | Swapped Azure/OpenAI for Google Gemini (gemini-embedding-001 + chat model), Weaviate 1.27 X-Google-Studio-Api-Key header, 01_Ingestion backfill via `airflow backfill create` (Airflow 3), Streamlit chat answering from Weaviate search (checks for UUID determinism and idempotency still pending) |
| 15 | Operating Airflow | StatsD -> Prometheus -> Grafana dashboard (6 panels), forced failure captured in the dashboard, failure email via Gmail SMTP |
| 16-17 | Securing Airflow / Deployment options | Checked the auth manager (FAB) and login account source, confirmed that an empty Fernet key stores connection passwords in plain text, compared managed services and Helm DAG deployment options (reading only) |

## Environment
- AWS EC2 (Ubuntu), Docker Compose
- Apache Airflow 3.1 (CeleryExecutor: scheduler, dag-processor, api-server, worker, triggerer, Postgres, Redis)
