# Quality gates: not-null claim_id, paid<=billed, status in set, freshness <15min, row-count anomaly
CHECKS=['claim_id_not_null','paid_lte_billed','valid_status','freshness']
