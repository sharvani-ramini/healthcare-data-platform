"""Ingest claims files/APIs to Bronze (ADLS/S3), schema-on-read, audit columns."""
import datetime
def ingest(records, source):
    return [{**r,'_source':source,'_ingested_at':datetime.datetime.utcnow().isoformat()} for r in records]
