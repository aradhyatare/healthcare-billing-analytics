{% macro classify_procedure(procedure_code_column) %}
    case
        when {{ procedure_code_column }} like '99%' then 'Evaluation and Management'
        when {{ procedure_code_column }} like '00%' then 'Anesthesia'
        when {{ procedure_code_column }} like '10%' then 'Surgery'
        when {{ procedure_code_column }} like 'J%' then 'Pharmaceutical'
        else 'Other/Specialty'
    end
{% endmacro %}