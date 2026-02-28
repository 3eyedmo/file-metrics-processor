import pandas as pd
from app.metrics import extract_metrics


def test_extract_metrics():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    result = extract_metrics(df)

    assert result["row_count"] == 3
    assert result["column_count"] == 2
    assert "numeric_summary" in result
