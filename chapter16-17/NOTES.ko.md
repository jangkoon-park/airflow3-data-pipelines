# 16·17장: 보안과 배포

읽기 중심. 확인은 12장 Compose 환경(Airflow 3.1.2)에서 함.
Kubernetes, Helm, LDAP, Vault는 설치하지 않음.

## 확인한 것
- auth manager: Compose에서 지정한 FabAuthManager. Airflow 3 기본값은 SimpleAuthManager.
- 로그인 계정: airflow-init이 만든 Admin 계정 하나.
- Fernet 키: 비어 있어 테스트 Connection 비밀번호가 평문으로 저장됨(is_encrypted = f).

## 운영이라면
- Connection 저장 전에 Fernet 키를 설정하고 백업한다.
- 사람마다 계정을 만들고 알맞은 역할을 준다.
- UI는 HTTPS로 연다.
- 조회 순서: secrets backend, 환경변수, 메타DB.

## 배포 (읽기만)
| 방식 | DAG 배포 | executor |
|---|---|---|
| Astronomer | CLI 또는 Git | Astro, Celery, Kubernetes |
| Cloud Composer | GCS 버킷 | Celery, Kubernetes |
| MWAA | S3 버킷 | Celery |
| 현재 (EC2 + Compose) | dags 폴더 마운트 | Celery |

Helm의 DAG 배포: 이미지에 굽기, PV, git-sync. 이 레포의 후보는 git-sync.
