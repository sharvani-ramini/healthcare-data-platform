"""Airflow DAG: ingest -> silver -> quality gate -> gold -> dbt -> BI refresh, retries + SLA alerts."""
DAG_ID='healthcare_data_platform_daily'
TASKS=['ingest','silver','quality_gate','gold','dbt_run','dbt_test','powerbi_refresh','tableau_extract']
