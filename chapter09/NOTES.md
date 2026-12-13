# Chapter 09 — Extending Airflow with custom operators and sensors

Environment: Airflow 3.1.2, Docker Compose, MovieLens API container.

## What I verified
1. A deferrable sensor always defers. A trigger row exists in the DB only while the task is deferred (`trigger_id`, `triggerer_id`) and is cleaned up afterwards.
2. Data available: `Found ratings` -> TriggerEvent -> task resumes -> success. Data missing: re-check every 30s, then `TaskDeferralTimeout` after the 60s execution_timeout -> failed.
3. Containers run the pip-installed copy of the package, not the source tree. Verify the change inside the container after recreating it.
4. In Airflow 3, resolving a connection inside `asyncio.to_thread` in a trigger kills the Triggerer (`Response read out of order`). Fix: call `hook.get_conn()` once before the loop.
5. The same two paths were verified for both `custom` and the packaged `airflow_movielens`.

## Book errors / Airflow 3 differences
- Book trigger: `found_records = True` means the loop never runs; `check_interval` is undefined.
- `apply_defaults` is removed; import `BaseOperator` / `BaseSensorOperator` from `airflow.sdk`.
- `super().__init__(source=None)` in the hook was replaced with `super().__init__()`.
- `serialize()` must return the installed package path (`airflow_movielens.triggers...`).
- Manual runs use a data_interval based on run time, not logical_date. Use backfill to test specific dates (one running backfill per DAG).
- Restarting several containers at once corrupts the shared `build` volume (empty wheel). Compose changes need `up -d`, not `restart`.
- Typo `{{data_interval_start | ds}}}` (extra brace) remains in the operator default.
