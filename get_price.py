import requests

def get_bitcoin_price():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd,uah"
    }

    data = requests.get(url, params=params).json()
    price_usd = data["bitcoin"]["usd"]
    price_uah = data["bitcoin"]["uah"]
    return price_usd, price_uah
