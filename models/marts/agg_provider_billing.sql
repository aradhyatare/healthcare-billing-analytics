{{
    config(
        materialized='table'
    )
}}

{% set claim_statuses = ['paid', 'denied', 'pending', 'appealed'] %}

with enriched_claims as (
    select * from {{ ref('int_claims_enriched') }}
)

select
    provider_id,
    provider_name,
    provider_specialty,
    procedure_category,
    claim_month,
    count(claim_id) as total_claim_volume,
    
    {% for status in claim_statuses %}
    sum(case when claim_status = '{{ status }}' then 1 else 0 end) as count_{{ status }}_claims,
    sum(case when claim_status = '{{ status }}' then billed_amount else 0 end) as total_{{ status }}_billed
    {% if not loop.last %},{% endif %}
    {% endfor %}

from enriched_claims
group by 1, 2, 3, 4, 5