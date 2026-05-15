import sqlite3

def load(df):
    conn = sqlite3.connect("crypto_pipeline.db")
    df.to_sql("bitcoin_prices", conn,
              if_exists="append", index=False)
    conn.close()
    print("Load done — data saved to crypto_pipeline.db")

def load(df):
    import sqlite3

    if df is None:
        print("❌ No data to load")
        return

    try:
        conn = sqlite3.connect("crypto_pipeline.db")
        df.to_sql("bitcoin_prices", conn, if_exists="append", index=False)
        conn.close()

        print("Load done — data saved to crypto_pipeline.db")

    except Exception as e:
        print("❌ Load Error:", e)