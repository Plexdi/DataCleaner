import re

class ValueParser:
    def apply(self, df):
        if "Value" in df.columns:
            def parse_value(v):
                if isinstance(v, str):
                    v = v.strip()
                    if v == "Free": 
                        return 0
                    v = v.replace("€", "").replace("M", "e6").replace("K", "e3")
                    try:
                        return float(eval(v))
                    except Exception:
                        return None
                return v
            df["Value"] = df["Value"].apply(parse_value)
        return df
