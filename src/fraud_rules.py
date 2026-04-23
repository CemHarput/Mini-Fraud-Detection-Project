def fraud_rule(row):

    if row["amount"] > 5000 and row["category"] == "crypto":
        return 1

    return 0


def add_fraud_flag(df):

    df["fraud_flag"] = df.apply(fraud_rule, axis=1)

    return df
