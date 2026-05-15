import pandas as pd
from datetime import datetime

def transform(data):
    df = pd.DataFrame([{
        "currency": "USD",
        "rate": data["bitcoin"]["usd"],
        "description": "Bitcoin Price",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }])

    # data quality check
    df = df[df["rate"] > 0]
    df = df.dropna()

    print(f"Transform done — {len(df)} clean record(s) ready")
    return df

def transform(data):
    import pandas as pd
    from datetime import datetime

    try:
        rate = data["bitcoin"]["usd"]

        df = pd.DataFrame([{
            "currency": "USD",
            "rate": rate,
            "description": "Bitcoin Price",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }])

        df = df[df["rate"] > 0]
        df = df.dropna()

        print(f"Transform done — {len(df)} clean record(s) ready")
        return df

    except Exception as e:
        print("❌ Transform Error:", e)
        return None