import requests

def extract():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()   # raises error if status != 200
        data = response.json()
        
        print("Extract done — data fetched successfully")
        return data

    except requests.exceptions.RequestException as e:
        print("❌ API Error:", e)
        return None