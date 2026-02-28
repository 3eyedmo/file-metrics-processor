import json
import sys
from app.processor import FileProcessor


def main():
    if len(sys.argv) != 2:
        print("Usage: python run.py <file_path>")
        sys.exit(1)

    processor = FileProcessor()
    result = processor.process(sys.argv[1])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
