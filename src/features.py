import numpy as np
def add_features(df):
    df["is_large"] = np.where(df["amount"]>2000, 1, 0)
    return df