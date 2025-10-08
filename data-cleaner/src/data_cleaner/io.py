#used for loading/saving dataset 

import pandas as pd

def load_CSV(path: str) -> pd.DataFrame:
    if path.endswith('.csv'):
        return pd.read_csv(path)
    elif path.endswith(".parquet"):
        return pd.read_parquet(path)
    else: 
        raise ValueError("Unsupported file type. Use .csv or .parquet")
    
def save(df: pd.DataFrame, path: str):
    if path.endswith(".csv"):
        df.to_csv(path, index=False)
    elif path.endswith(".parquet"):
        df.to_parquet(path, index=False)
    else:
        raise ValueError("Unsupported file type. Use .csv or .parquet")
