import requests
ELECTRICITY_PRICE = 0.10
HASHRATE_TH = 500   # terahashes per second
POWER_KW = 5.3        # kilowatts
BLOCK_TIME_SECONDS = 600   # 10 minutes
def get_bitcoin_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    return requests.get(url).json()["bitcoin"]["usd"]
def get_bitcoin_difficulty():
    return float(requests.get("https://blockchain.info/q/getdifficulty").text)
def get_block_reward():
    return float(requests.get("https://blockchain.info/q/bcperblock").text)
def difficulty_to_hashrate(difficulty):
    return difficulty * (2**32) / BLOCK_TIME_SECONDS
def expected_btc_mined_per_hour(my_hashrate_hs, network_hashrate_hs, block_reward):
    share = my_hashrate_hs / network_hashrate_hs
    blocks_per_hour = 3600 / BLOCK_TIME_SECONDS
    return share * blocks_per_hour * block_reward
def electricity_cost(hours):
    return POWER_KW * hours * ELECTRICITY_PRICE
def calc(hours):
    btc_price = get_bitcoin_price()
    difficulty = get_bitcoin_difficulty()
    block_reward = get_block_reward()

    network_hashrate = difficulty_to_hashrate(difficulty)
    my_hashrate = HASHRATE_TH * 1e12

    btc_earned_per_hour = expected_btc_mined_per_hour(
        my_hashrate, network_hashrate, block_reward
    )
    btc_earned_total = btc_earned_per_hour * hours

    revenue_usd = btc_earned_total * btc_price
    cost_usd = electricity_cost(hours)
    profit_usd = revenue_usd - cost_usd
    res = ""
    res += f"Майнили годин:               {hours}\n"
    res += f"Ціна біткоіну (USD):         ${btc_price:,.2f}\n"
    res += f"Зароблено біткоіну:         {btc_earned_total:.10f} BTC\n"
    res += f"Отримано:                         ${revenue_usd:.2f}\n"
    res += f"Ціна електроенергії:        ${cost_usd:.2f}\n"
    res += f"---------------------------------------\n"
    res += f"Прибуток:                           ${profit_usd:.2f}\n"
    return res

