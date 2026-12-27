# Chapter 15 - Operating Airflow (monitoring and alerts)

Built on top of the chapter 13 environment: Airflow -> StatsD exporter -> Prometheus -> Grafana.

## Verified
- Prometheus targets are up and Airflow metrics are collected.
- A DAG that always fails (fail_test) shows up in the Grafana failure panel.
- A task failure sends an email through Gmail SMTP (SmtpNotifier in on_failure_callback).
- All concurrency settings are Airflow defaults (32 / 16 / 16 / 16). On a 2 CPU host, CPU is likely to be the limit first.

## How to use
- Copy compose.monitoring.yaml and monitoring/ into the chapter 13 folder and add the file to COMPOSE_FILE.
- Create monitoring/smtp.env with ALERT_EMAIL and AIRFLOW_CONN_SMTP_DEFAULT (Gmail app password). It is not in this repo.
- Import monitoring/grafana-dashboard.json in Grafana and select your Prometheus data source.

## Skipped
- Edge executor, Redis exporter, DAG-level failure callback.
