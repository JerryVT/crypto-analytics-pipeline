select
    coin,
    date_trunc('day', ts) as day,
    min(price) as min_price,
    max(price) as max_price,
    avg(price) as avg_price
from {{ ref('stg_crypto_prices') }}
group by coin, date_trunc('day', ts)