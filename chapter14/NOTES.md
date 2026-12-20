# Chapter 14: RAG pipeline with Airflow and Weaviate (Gemini version, in progress)

## What I verified
- Replaced Azure/OpenAI with Google Gemini in the whole RAG pipeline
  (embeddings: models/gemini-embedding-001, 3072 dims; chat: gemini-3.8-flash).
- Weaviate 1.27.0 needs the X-Google-Studio-Api-Key header; the 01_Ingestion DAG
  stored vectors for 2024-10-01, then 2024-10-02..07 via `airflow backfill create`
  (Airflow 3 removed `dags backfill`); all runs succeeded.
- The Streamlit chat (port 8084) answers from Weaviate search results end to end.
- Chat container needed GOOGLE_API_KEY, while ingestion used GEMINI_API_KEY:
  the same key under two variable names.
- gemini-2.0-flash returned 404 (model retired), so the model name had to be updated.

## Not done yet
- Per-step checks (UUID determinism, idempotency tests, object counts)
- The three RAG prompt checks (in DB / not in DB / ingredient + Korean)

---

# 14장: Airflow와 Weaviate로 만드는 RAG 파이프라인 (Gemini 버전, 진행 중)

## 직접 확인한 것
- 전체 RAG 파이프라인을 Azure/OpenAI에서 Google Gemini로 교체했다
  (임베딩: models/gemini-embedding-001, 3072차원 / 챗: gemini-3.8-flash).
- Weaviate 1.27.0은 X-Google-Studio-Api-Key 헤더가 필요하다. 01_Ingestion DAG로
  2024-10-01을 적재했고, `airflow backfill create`로 2024-10-02~07을 백필해 모두 성공했다
  (Airflow 3에서는 `dags backfill`이 제거됨).
- Streamlit 챗(8084)이 Weaviate 검색 결과를 근거로 답하는 전체 흐름을 확인했다.
- 챗 컨테이너는 GOOGLE_API_KEY, 적재는 GEMINI_API_KEY를 읽었다. 같은 키를 두 변수 이름으로 넘겼다.
- gemini-2.0-flash는 404(모델 종료)라서 모델명을 바꿔야 했다.

## 아직 안 한 것
- 단계별 점검(UUID 결정성, 멱등성 테스트, 객체 수)
- RAG 프롬프트 3가지 검증(DB에 있음 / 없음 / 재료 추천 + 한국어)
