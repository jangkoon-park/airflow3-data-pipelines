# Chapter 07: Triggering workflows with external input

## What I verified
- **FileSensor** (`02`, `03`): Without the file, the log shows repeated pokes; creating the file moves the task to success. The sensor uses `fs_conn_id="fs_default"` (set by `AIRFLOW_CONN_FS_DEFAULT`), and `/data` is a named volume shared by all Airflow containers.
- **PythonSensor** (`04`, `05`): Checks both `data-*.csv` and `_SUCCESS` so a half-finished upload does not pass. In the repo code, `glob(...)` returns a generator, which is truthy even with zero files, so the sensor effectively checks only `_SUCCESS`. Fixed in the `_lab` copy with `any()`.
- **Sensor deadlock** (`06`, `07`): With `catchup=True` and a start date 14 days back, running sensors filled the task slots and new tasks could not start. `06` was paused right after the observation.
- **Reschedule mode** (`08`): Under the same conditions the sensor shows `up_for_reschedule` and releases its slot between checks.
- **DAG run conf via CLI** (`11`): `airflow dags trigger -c '{"supermarket_id": 1}'` passed the value, read in the task with `context["dag_run"].conf`.
- **REST API** (`11`): Airflow 3 uses `/api/v2` with a token, not `/api/v1` with basic auth. Triggered a run with `{"supermarket_id": 2}`; all 3 tasks succeeded.
- **Kafka trigger** (`12`): `MessageQueueTrigger` -> `AssetWatcher` -> `Asset` -> `schedule=[asset]`. A message on topic `events` was printed by `apply_function` in the triggerer log (`Value in message is b'{"supermarket_id": 1, "promotion": "discount"}'`), raised an asset event, and `12_kafka_trigger` ran with all 3 tasks successful.

## Summary
- **Sensors**: FileSensor = one path (wildcards allowed) / PythonSensor = any condition returned as True/False
- **Sensor modes**: poke = the worker waits and holds the slot (deadlock risk) / reschedule = the scheduler re-runs the check, slot released / deferrable = the triggerer waits asynchronously, slot released
- **External triggers**: schedule = time / sensor = the DAG polls / CLI = manual or scripts on the server / REST API = external systems (CI/CD, S3 + Lambda) / message queue = event from another system or Airflow instance / asset event = data-based dependency

## My additions
- `03_file_sensor_example_lab.py`: FileSensor copy for the poke-then-success test
- `04_PythonSensor_example_lab.py`: glob generator bug vs `any()` fix
- `08_reschedule_mode_example_lab.py`: reschedule / deferrable comparison copy
- `src/custom/kafka_util.py` + `setup.py`: included because `12_kafka_trigger` imports `apply_function` from the custom package

## Notes
- Deferrable sensors (`deferred` state, triggerer log) were not verified in this run.
- `02` / `03` wait for `data.csv`, but the repo README only creates `data-1.csv` and `_SUCCESS`, so they never pass as documented.
- Listing 7.2 comment says a 5-minute timeout; the repo and the log use 600 seconds.
- Listing 7.6: indentation outside `with DAG`, `schedule=None` with 1 task vs the repo's cron schedule with 3 tasks, and a different dag_id in the log. The repo files were used as the reference.
- Listing 7.7: `/api/v1` with basic auth does not work in Airflow 3. The request sends `"supermarket"` but the response shows `"supermarket_id"`.
- `datasets/events` became `assets/events` in Airflow 3.
- Docstring listing numbers in the repo follow the 1st edition (6.x), not the 2nd (7.x).
- Kafka: empty messages (`b''`) sent by pressing Enter in the console producer also reached `apply_function` and each created a DAG run (10 runs for 1 real message), because it returns True for any value. Filter in `apply_function` in real use.
- Asset-triggered runs have no `logical_date`, so date-dependent tasks need the asset event or `run_after` instead.
