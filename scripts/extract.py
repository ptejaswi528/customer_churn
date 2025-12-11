import os
import pandas as pd
def extract_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_bir = os.path.join(base_dir, "data", "raw")
    os.makedirs(data_bir, exist_ok=True)
    df = pd.read_csv(r'C:\Users\pteja\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv')
    raw_path = os.path.join(data_bir, 'telco_customer_churn.csv')
    df.to_csv(raw_path, index=False)
    print(f"Data extracted and saved to {raw_path}")
    return raw_path


if __name__ == "__main__":
    extract_data()