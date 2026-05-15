# 🚀 Crypto ETL Data Pipeline

An end-to-end ETL (Extract, Transform, Load) pipeline that fetches real-time Bitcoin price data from a public REST API, performs data transformation and validation using Python and Pandas, and stores structured records in a SQLite database.

---

## 📌 Features

* Extracts live cryptocurrency data using REST API
* Transforms raw JSON into structured tabular format
* Performs data validation and cleaning
* Handles API failures with error handling
* Stores data persistently in SQLite database
* Modular pipeline design (Extract → Transform → Load)

---

## 🛠️ Tech Stack

Python | Pandas | SQLite | REST API | Git

---

## ⚙️ Pipeline Stages

### 🔹 Extract

Fetches real-time Bitcoin price data from CoinGecko public API using HTTP requests.

### 🔹 Transform

* Converts raw JSON into structured DataFrame
* Cleans and validates data (removes null/invalid values)
* Adds timestamp for tracking historical data

### 🔹 Load

Stores processed data into a SQLite database (`crypto_pipeline.db`) for persistence and future analysis.

---

## 🌐 API Used

* CoinGecko Public API (no API key required)

---

## ▶️ How to Run

```bash
pip install pandas requests
python main.py
```

---

## 📂 Project Structure

```
crypto_etl_pipeline/
│── extract.py      # Fetch data from API
│── transform.py    # Clean & structure data
│── load.py         # Store data in database
│── main.py         # Run full pipeline
```

---

## 📊 Output

* A SQLite database file: `crypto_pipeline.db`
* Table: `bitcoin_prices`
* Each run inserts a new record with timestamp

---

## 🔒 Error Handling

* Handles API failures and network issues
* Prevents pipeline execution on extract failure
* Ensures safe and reliable data processing

---

## 🚀 Future Improvements

* Add scheduling (cron / Task Scheduler)
* Integrate logging instead of print statements
* Build dashboard using Streamlit
* Extend to multiple cryptocurrencies

---

## 💡 Key Learning

This project demonstrates real-world data engineering concepts including API integration, data transformation, pipeline design, and reliable data handling.
