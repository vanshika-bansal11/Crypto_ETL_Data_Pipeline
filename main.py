from extract import extract
from transform import transform
from load import load

if __name__ == "__main__":
    print("--- ETL Pipeline Starting ---")
    
    raw_data = extract()
    
    if raw_data is None:
        print("❌ Pipeline stopped due to extract failure")
    else:
        clean_data = transform(raw_data)
        load(clean_data)
        print("--- Pipeline Complete ---")