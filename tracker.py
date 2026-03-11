
import requests

RPC_URL = "https://rpc.ankr.com/eth"

wallets = [
    "0x0000000000000000000000000000000000000000",
]

def get_balance(addr):
    payload = {
        "jsonrpc":"2.0",
        "method":"eth_getBalance",
        "params":[addr,"latest"],
        "id":1
    }
    r = requests.post(RPC_URL,json=payload).json()
    return int(r["result"],16)/1e18

for w in wallets:
    print(w, get_balance(w),"ETH")
