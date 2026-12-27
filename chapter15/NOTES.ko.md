# 15장 - Airflow 운영 (모니터링과 알림)

13장 환경 위에 구성: Airflow -> StatsD exporter -> Prometheus -> Grafana.

## 확인한 것
- Prometheus target이 모두 up이고 Airflow 수치가 수집된다.
- 항상 실패하는 DAG(fail_test)가 Grafana 실패 패널에 잡힌다.
- 태스크가 실패하면 지메일 SMTP로 메일이 온다(on_failure_callback에 SmtpNotifier 사용).
- 동시 실행 설정은 모두 Airflow 기본값(32 / 16 / 16 / 16)이다. CPU 2개 서버에서는 CPU가 먼저 한계가 될 것으로 본다.

## 사용 방법
- compose.monitoring.yaml과 monitoring/을 13장 폴더에 복사하고 COMPOSE_FILE에 추가한다.
- monitoring/smtp.env에 ALERT_EMAIL과 AIRFLOW_CONN_SMTP_DEFAULT(지메일 앱 비밀번호)를 넣는다. 이 파일은 레포에 없다.
- Grafana에서 monitoring/grafana-dashboard.json을 가져오고 Prometheus 데이터 소스를 선택한다.

## 건너뛴 것
- Edge executor, Redis exporter, DAG 단위 실패 콜백.
