import pandas as pd
from pathlib import Path
from typing import Dict, Any

from .exceptions import InvalidFileFormatError
from .validators import validate_file
from .metrics import extract_metrics
from .logger import setup_logger

logger = setup_logger(__name__)


class FileProcessor:
    SUPPORTED_FORMATS = {".csv", ".json"}

    def process(self, file_path: str) -> Dict[str, Any]:
        path = Path(file_path)
        validate_file(str(path))

        if path.suffix not in self.SUPPORTED_FORMATS:
            raise InvalidFileFormatError(f"Unsupported file format: {path.suffix}")

        logger.info(f"Processing file: {path.name}")

        if path.suffix == ".csv":
            df = pd.read_csv(path)
        else:
            df = pd.read_json(path)

        return extract_metrics(df)
