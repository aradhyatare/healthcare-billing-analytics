{% macro generate_quarantine(source_model, failure_condition, quarantine_reason) %}

    {{ config(materialized='table') }}

    with source_data as (
        select * from {{ ref(source_model) }}
    )

    select
        *,
        '{{ quarantine_reason }}' as quarantine_reason,
        current_timestamp as quarantined_at
    from source_data
    -- Dynamically apply the failure condition passed into the macro
    where {{ failure_condition }}

{% endmacro %}