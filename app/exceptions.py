class FileProcessingError(Exception):
    """Base exception for file processing errors."""


class InvalidFileFormatError(FileProcessingError):
    """Raised when an unsupported file format is provided."""


class FileValidationError(FileProcessingError):
    """Raised when file validation fails."""
