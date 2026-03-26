{{ 
    generate_quarantine(
        source_model = 'stg_claims', 
        failure_condition = 'allowed_amount > billed_amount', 
        quarantine_reason = 'Logic Error: Allowed amount exceeds Billed amount'
    ) 
}}