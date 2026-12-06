# Chapter 08 – Communicating with external systems

## What I verified
- **S3CopyObjectOperator** against a local S3-compatible store (Silo, MinIO-compatible, `mcli`).
- **SageMaker DAG / Chalice API**: read and traced only (6 tasks, image_uris, RecordIO). Not run, to avoid AWS cost.
- **Custom PostgresToS3Operator**: PostgresHook query → in-memory CSV → S3Hook upload.
  - Fixed `ModuleNotFoundError: custom` by adding `PYTHONPATH=/opt/airflow/dags`.
- **DockerOperator** (`numbercruncher` image) reading the CSVs and computing top-5 price increases/decreases.
  - Docker socket `Permission denied` → added host socket GID via `group_add: ["988"]`.
  - pandas merge error (`float64` vs `object`) → read all columns as `str`, then normalize `id`, `price`, `download_date`; rebuilt the image.
- **Empty CSV problem**: the query uses `data_interval_start`~`data_interval_end`.
  Logical date 2025-03-02 rendered `2025-02-01 ~ 2025-03-01` (no data).
  Running with 2025-04-01 covered March → 9.0 MiB CSV, 39,076 rows read by the container.

## Lessons
- Check the rendered SQL with `airflow tasks render` before blaming the operator.
- Containers launched by DockerOperator run on the host engine: rebuild the image after code changes.
