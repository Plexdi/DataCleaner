class Whitespace:
    def __init__(self, columns):
        self.columns = columns

    def apply(self, df):
        missing = [c for c in self.columns if c not in df.columns]
        if missing:
            print(f"[trim_whitespace] Skipping missing columns: {missing}")
        for c in self.columns:
            if c in df.columns:
                df[c] = df[c].astype("string").str.strip()
        return df
