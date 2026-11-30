import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from logic import validate_records


def load_records(path):
    """Читает и проверяет список целиком. Ошибки передаются вызывающей функции."""
    with open(path, encoding="utf-8") as file:
        records = json.load(file)
    validate_records(records)
    return records


def save_records(path, records):
    """Сохраняет список в UTF-8. При ошибке исходный файл остаётся целым."""
    validate_records(records)
    path = Path(path)
    temporary = None
    try:
        with NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as file:
            temporary = Path(file.name)
            json.dump(records, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
