from web3 import Web3

provider = None

def connect_wallet():
    global provider
    provider = Web3(Web3.HTTPProvider("https://mainnet.infura.io/v3/YOUR_INFURA_ID"))
    return provider

def get_balance(address: str):
    if provider is None:
        connect_wallet()
    balance = provider.eth.get_balance(address)
    return Web3.from_wei(balance, 'ether')
