# 12장 - Best practices

범위: Dynamic Task Mapping만 실습. 정적 점검, DAG factory, Pool은 건너뜀.

## 확인한 것
- 매핑된 태스크 수가 실행 시점의 API 응답 건수를 따라간다: 리뷰 9건 -> 태스크 9개(자동 실행), 10건 -> 10개(수동 실행).
- 메타데이터 DB(task_instance, task_map)에서 건수를 확인했다.
