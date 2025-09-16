select
    cast(datetime as timestamp) as ts,
    lower(coin_id) as coin,
    cast(price as numeric) as price
from raw.crypto_prices
