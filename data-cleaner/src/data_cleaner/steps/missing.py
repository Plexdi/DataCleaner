import pandas as pd

class FillMissing:
    def __init__(self, strategy):
        self.strategy = strategy

    def apply(self, df):
        # Treat empty strings as missing (after whitespace step)
        df = df.replace({"": pd.NA})

        for col, rule in self.strategy.items():
            if col not in df.columns:
                print(f"[handle_missing] Column '{col}' not found; skipping")
                continue
            elif rule == "drop":
                df = df[df[col].notna()]
            elif rule == "median":
                df[col] = df[col].fillna(df[col].median(numeric_only=True))
            elif rule == "mean":
                df[col] = df[col].fillna(df[col].mean(numeric_only=True))
            elif rule == "mode":
                mode = df[col].mode(dropna=True)
                df[col] = df[col].fillna(mode.iloc[0] if not mode.empty else pd.NA)
            else:
                # constant fill (string/number)
                df[col] = df[col].fillna(rule)
        return df
