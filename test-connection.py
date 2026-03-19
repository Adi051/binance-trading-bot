from bot.client import get_client

def test_connection():
    try:
        client = get_client()

        print(" Connecting to Binance Futures Testnet...")

        
        server_time = client.futures_time()
        print(" Server Time:", server_time)

        
        balance = client.futures_account_balance()
        print(" Account Balance:")
        
        for asset in balance:
            if asset['asset'] == 'USDT':
                print(f"USDT Balance: {asset['balance']}")

        print("\n Connection Successful!")

    except Exception as e:
        print(" Connection Failed!")
        print("Error:", str(e))


if __name__ == "__main__":
    test_connection()