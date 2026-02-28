import pandas as pd
from typing import Dict, Any


def extract_metrics(df: pd.DataFrame) -> Dict[str, Any]:
    numeric_cols = df.select_dtypes(include="number")

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "numeric_summary": numeric_cols.describe().to_dict()
    }
