# Chapters 16-17: Security and deployment

Mostly reading. Checks were run on the chapter 12 Compose stack (Airflow 3.1.2).
Kubernetes, Helm, LDAP and Vault were not installed.

## Checked
- Auth manager: FabAuthManager, set in Compose. The Airflow 3 default is SimpleAuthManager.
- Login account: created by airflow-init as a single Admin user.
- Fernet key: empty, so a test connection password was stored in plain text (is_encrypted = f).

## For production
- Set a Fernet key before saving connections, and back it up.
- Give each person an account with a suitable role.
- Serve the UI over HTTPS.
- Lookup order: secrets backend, environment variables, metadata DB.

## Deployment (reading only)
| Option | DAG deployment | Executor |
|---|---|---|
| Astronomer | CLI or Git | Astro, Celery, Kubernetes |
| Cloud Composer | GCS bucket | Celery and Kubernetes |
| MWAA | S3 bucket | Celery |
| This setup (EC2 + Compose) | Mounted dags folder | Celery |

Helm DAG options: baked image, persistent volume, git-sync. Candidate for this repo: git-sync.
