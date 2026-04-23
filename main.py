# main.py

import pandas as pd
import os
from src.clean import clean
from src.features import add_features
from src.fraud_rules import add_fraud_flag


def load_data(path: str) -> pd.DataFrame:
    """Load dataset."""
    return pd.read_csv(path)



def main():
    print("Starting fraud analysis project...")

    file_path = "data/fake_banking_transactions.csv"

    df = load_data(file_path)

    
    df = clean(df)
    df = add_features(df)
    df = add_fraud_flag(df)

    print(df.head())

    print("\nProcessed data:")
    print(df[["amount", "category", "is_large", "fraud_flag"]].head(20))

    print("\nFraud Count:")
    print(df["fraud_flag"].value_counts())

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/clean_transactions.csv", index=False)


if __name__ == "__main__":
    main()
