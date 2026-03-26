with source as (
    select * from read_parquet('data_lake/providers.parquet')
)

select
    cast(provider_id as string) as provider_id,
    cast(provider_name as string) as provider_name,
    cast(provider_specialty as string) as provider_specialty,
    cast(npi as string) as npi
from source