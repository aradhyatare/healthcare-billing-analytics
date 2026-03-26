with claims as (
    select * from {{ ref('stg_claims') }}
),

providers as (
    select * from {{ ref('stg_providers') }}
)

select
    c.claim_id,
    c.patient_id,
    c.provider_id,
    p.provider_name,
    p.provider_specialty,
    c.procedure_code,
    {{ classify_procedure('c.procedure_code') }} as procedure_category,
    c.billed_amount,
    c.allowed_amount,
    (c.billed_amount - c.allowed_amount) as financial_variance,
    c.claim_date,
    c.claim_month,
    c.claim_status
from claims c
left join providers p 
    on c.provider_id = p.provider_id
-- THE FIX: Only allow logically valid claims to proceed downstream
where c.allowed_amount <= c.billed_amount