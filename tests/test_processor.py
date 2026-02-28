import pandas as pd
import pytest
from app.processor import FileProcessor
from app.exceptions import InvalidFileFormatError


def test_invalid_format(tmp_path):
    p = tmp_path / "data.txt"
    p.write_text("invalid")

    with pytest.raises(InvalidFileFormatError):
        FileProcessor().process(str(p))


def test_csv_processing(tmp_path):
    p = tmp_path / "data.csv"
    df = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    df.to_csv(p, index=False)

    result = FileProcessor().process(str(p))
    assert result["row_count"] == 2
