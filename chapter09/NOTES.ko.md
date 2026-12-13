# 9장 — 커스텀 오퍼레이터와 센서로 Airflow 확장하기

환경: Airflow 3.1.2, Docker Compose, MovieLens API 컨테이너.

## 직접 확인한 것
1. Deferrable Sensor는 항상 defer합니다. DB의 trigger 행은 deferred 상태일 때만 존재하며(`trigger_id`, `triggerer_id`), 끝나면 정리됩니다.
2. 데이터 있음: `Found ratings` -> TriggerEvent -> 재개 -> success. 데이터 없음: 30초마다 재조회 후 60초 execution_timeout이 지나면 `TaskDeferralTimeout` -> failed.
3. 컨테이너는 소스 폴더가 아니라 pip로 설치된 복사본을 실행합니다. 컨테이너를 재생성한 뒤 안에서 반영 여부를 확인해야 합니다.
4. Airflow 3에서 Trigger 안의 `asyncio.to_thread`로 connection을 조회하면 Triggerer가 죽습니다(`Response read out of order`). 해결: 루프 전에 `hook.get_conn()`을 한 번 호출.
5. `custom`과 패키지화한 `airflow_movielens` 모두 같은 두 경로로 검증했습니다.

## 책 오류 / Airflow 3 차이
- 책의 Trigger: `found_records = True`라 루프가 실행되지 않고, `check_interval`은 정의되지 않았습니다.
- `apply_defaults` 제거. `BaseOperator` / `BaseSensorOperator`는 `airflow.sdk`에서 import.
- Hook의 `super().__init__(source=None)`을 `super().__init__()`으로 교체.
- `serialize()`는 설치된 패키지 경로(`airflow_movielens.triggers...`)를 반환해야 합니다.
- 수동 실행의 data_interval은 logical_date가 아니라 실행 시점 기준입니다. 날짜 지정 테스트는 backfill을 사용하고, DAG당 동시에 하나만 실행됩니다.
- 여러 컨테이너를 동시에 재시작하면 공유 `build` 볼륨 때문에 빈 wheel이 생깁니다. compose 변경은 `restart`가 아니라 `up -d`로 반영합니다.
- 오퍼레이터 기본값에 `{{data_interval_start | ds}}}`(중괄호 하나 더) 오타가 남아 있습니다.
