{{ 
    generate_quarantine(
        source_model = 'stg_claims', 
        failure_condition = 'provider_id is null', 
        quarantine_reason = 'Data Quality: Missing Provider ID'
    ) 
}}