with source as (
    select * from read_parquet('data_lake/claims.parquet')
)

select
    cast(claim_id as string) as claim_id,
    cast(patient_id as string) as patient_id,
    cast(provider_id as string) as provider_id,
    cast(diagnosis_code as string) as diagnosis_code,
    cast(procedure_code as string) as procedure_code,
    cast(billed_amount as double) as billed_amount,
    cast(allowed_amount as double) as allowed_amount,
    cast(claim_date as date) as claim_date,
    date_trunc('month', cast(claim_date as date)) as claim_month,
    lower(status) as claim_status
from source