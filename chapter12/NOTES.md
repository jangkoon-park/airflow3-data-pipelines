# Chapter 12 - Best practices

Scope: Dynamic Task Mapping only. Linting, DAG factories and pools were skipped.

## Verified
- The number of mapped task instances follows the API response at run time: 9 reviews -> 9 tasks (scheduled run), 10 reviews -> 10 tasks (manual run).
- Counts were confirmed in the metadata DB (task_instance, task_map).
