-- This test checks the intermediate layer for logical billing errors.
-- It will fail if any records are returned.

select
    claim_id,
    provider_id,
    billed_amount,
    allowed_amount
from {{ ref('int_claims_enriched') }}
where allowed_amount > billed_amount