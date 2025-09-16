select *
from {{ ref('stg_crypto_prices') }}
where price < 0
