def clean_text(value):
    """Возвращает текст без крайних пробелов, при пустом значении вызывает ValueError."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Требуется непустой текст")
    return value.strip()


def validate_records(records):
    """Проверяет список без изменений. При ошибке вызывает ValueError."""
    if not isinstance(records, list):
        raise ValueError("В файле должен быть список")
    seen = set()
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {number} должна быть словарём")
        record_id = record.get("id")
        if type(record_id) is not int or record_id <= 0 or record_id in seen:
            raise ValueError(f"Запись {number}: неверный или повторный ID")
        seen.add(record_id)
        for field in ("title", "category"):
            try:
                clean_text(record.get(field))
            except ValueError as error:
                raise ValueError(f"Запись {number}: проверьте поле {field}") from error
        amount = record.get("amount")
        if type(amount) is not int or amount < 0:
            raise ValueError(f"Запись {number}: минуты должны быть целым числом от нуля")
        if type(record.get("completed")) is not bool:
            raise ValueError(f"Запись {number}: неверный статус")


def add_record(records, title, category, amount):
    """Добавляет занятие в список и возвращает его ID."""
    record_id = max((record["id"] for record in records), default=0) + 1
    record = dict(id=record_id, title=clean_text(title), category=clean_text(category),
                  amount=amount, completed=False)
    validate_records([record])
    records.append(record)
    return record_id


def find_records(records, query):
    """Возвращает совпадения по названию. Исходный список не меняется."""
    query = clean_text(query).casefold()
    return [record for record in records if query in record["title"].casefold()]


def set_completed(records, record_id, completed):
    """Устанавливает статус и возвращает True, при неизвестном ID — False."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим значением")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удаляет занятие и возвращает True, при неизвестном ID — False."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(index)
            return True
    return False


def statistics(records):
    """Возвращает количества занятий и суммы минут, не изменяя список."""
    categories = {}
    completed = 0
    for record in records:
        category = record["category"].strip()
        categories[category] = categories.get(category, 0) + record["amount"]
        if record["completed"]:
            completed += 1
    return dict(count=len(records), completed=completed, pending=len(records) - completed,
                minutes=sum(categories.values()), categories=dict(sorted(categories.items())))
