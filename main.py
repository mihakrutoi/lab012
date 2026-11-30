from pathlib import Path

from logic import add_record, clean_text, delete_record, find_records, set_completed, statistics
from storage import load_records, save_records


def read_text(prompt):
    while True:
        try:
            return clean_text(input(prompt))
        except ValueError as error:
            print(error)


def read_number(prompt, minimum):
    while True:
        try:
            number = int(input(prompt))
            if number >= minimum:
                return number
        except ValueError:
            pass
        print(f"Введите целое число от {minimum}.")


def yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("да", "нет"):
            return answer == "да"
        print("Введите да или нет.")


def show(records):
    if not records:
        print("Нет записей")
    for record in sorted(records, key=lambda item: item["id"]):
        status = "завершено" if record["completed"] else "не завершено"
        print(f'{record["id"]} | {record["title"]} | {record["category"]} | {record["amount"]} мин | {status}')


def show_statistics(records):
    result = statistics(records)
    print(f'Всего занятий: {result["count"]}')
    print(f'Завершено: {result["completed"]}')
    print(f'Не завершено: {result["pending"]}')
    print(f'Всего минут: {result["minutes"]}')
    for category, minutes in result["categories"].items():
        print(f"{category}: {minutes} мин")


def save(path, records):
    try:
        save_records(path, records)
    except (OSError, ValueError) as error:
        print("Ошибка сохранения:", error)
        return False
    print("Данные сохранены")
    return True


def main():
    path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(path)
    except FileNotFoundError:
        records = []
        print("Файла data.json нет. Начинаем с пустого списка.")
    except (OSError, ValueError) as error:
        print("Ошибка загрузки:", error)
        return

    while True:
        print("\nПлан музыкальных занятий")
        print("1. Показать занятия\n2. Добавить занятие\n3. Найти по названию")
        print("4. Изменить статус\n5. Удалить занятие\n6. Статистика")
        print("7. Сохранить\n8. Выйти")
        command = input("Команда: ").strip()
        if command == "1":
            show(records)
        elif command == "2":
            title = read_text("Название занятия: ")
            category = read_text("Категория (инструмент): ")
            amount = read_number("Продолжительность в минутах: ", 0)
            print("Добавлено занятие с ID", add_record(records, title, category, amount))
        elif command == "3":
            found = find_records(records, read_text("Часть названия: "))
            if found:
                show(found)
            else:
                print("Совпадений нет")
        elif command in ("4", "5"):
            record_id = read_number("ID занятия: ", 1)
            if not any(record["id"] == record_id for record in records):
                print("Занятие с таким ID не найдено")
            elif command == "4":
                set_completed(records, record_id, yes_no("Занятие завершено? (да/нет): "))
                print("Статус установлен")
            elif input("Для удаления введите да: ").strip() == "да":
                delete_record(records, record_id)
                print("Занятие удалено")
            else:
                print("Удаление отменено")
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save(path, records)
        elif command == "8":
            if not yes_no("Сохранить перед выходом? (да/нет): ") or save(path, records):
                return
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
