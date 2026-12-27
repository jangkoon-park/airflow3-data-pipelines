# 13장 - 뉴욕 택시와 Citi Bike 비교

흐름: Citi Bike API + 택시 파일 서버 -> MinIO(원본) -> pandas(정리한 parquet) -> Postgres -> 웹페이지. 15분마다 실행.

## 확인한 것
- nyc_dag의 태스크 6개가 모두 성공하고, 결과 페이지에서 평균 이동 시간을 비교할 수 있다.
- 저장 단계는 멱등하다: to_db 태스크 두 개를 다시 돌려도 행 수(택시 108, 자전거 54)가 그대로다. 같은 data interval의 행을 지우고 넣기 때문이다.

## 고친 것
- taxi_zones.zip 안의 파일이 하위 폴더에 있어 geopandas가 열지 못했다. zip 안의 .shp 경로를 직접 지정해 해결했다.
- MinIO 이미지를 받을 수 없어 pgsty/silo로 바꿨다(mc -> mcli).
- 디스크에 맞추려고 자전거 데이터는 12월과 1월만 넣었다(postgres-init.sh).

## 한계 (코드로 확인, 실행은 생략)
- 다운로드 단계는 재현되지 않는다: 자전거 API가 data interval이 아니라 호출 시점의 최근 15분을 준다. 시간 구간을 지정해서 요청하면 해결된다.
