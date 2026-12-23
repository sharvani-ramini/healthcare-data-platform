-- Star schema: fct_claims, dim_member, dim_provider, dim_date; clustering + masking policies
CREATE TABLE gold.fct_claims (claim_id STRING, member_key STRING, provider_id STRING, service_date DATE, billed NUMBER, paid NUMBER, status STRING);
