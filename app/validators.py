import os
from .exceptions import FileValidationError


def validate_file(path: str) -> None:
    if not os.path.exists(path):
        raise FileValidationError(f"File not found: {path}")

    if os.path.getsize(path) == 0:
        raise FileValidationError("File is empty")
