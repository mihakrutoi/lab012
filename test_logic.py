from logic import add_record, delete_record, find_records, set_completed, statistics, validate_records


def test_empty():
    assert statistics([]) == dict(count=0, completed=0, pending=0, minutes=0, categories={})


def test_names_and_ids():
    records = []
    add_record(records, '  Гаммы ', ' пиано ', 4)
    add_record(records, 'Гаммы', 'скрипка', 2)
    assert records[0]['category'] == 'пиано'
    assert records[0]['title'] == 'Гаммы'
    assert find_records(records, 'АММ') == records
    assert find_records(records, 'этюд') == []
    try:
        find_records(records, ' ')
    except ValueError:
        pass
    else:
        raise AssertionError('Ожидалась ошибка ValueError')
    assert delete_record(records, 1)
    assert add_record(records, 'Этюд', 'пиано', 0) == 3
    assert [r['id'] for r in records] == [2, 3]


def test_status_and_statistics():
    records = []
    add_record(records, 'А', 'скрипка', 4)
    add_record(records, 'Б', 'гитара', 2)
    assert not set_completed(records, 99, True)
    assert not delete_record(records, 99)
    assert set_completed(records, 2, True)
    set_completed(records, 2, True)
    result = statistics(records)
    assert result == dict(count=2, completed=1, pending=1, minutes=6, categories={'гитара': 2, 'скрипка': 4})
    assert list(result['categories']) == ['гитара', 'скрипка']
    set_completed(records, 2, False)
    assert not records[1]['completed']


def test_invalid_records():
    valid = dict(id=1, title='Этюд', category='пиано', amount=4, completed=False)
    invalid = [{}, [None], [{}], [valid, valid]]
    for field in valid:
        invalid.append([{k: v for k, v in valid.items() if k != field}])
    for field, value in (('id', True), ('id', 0), ('title', ' '), ('category', None), ('amount', True), ('amount', -1), ('amount', 1.5), ('completed', 0)):
        invalid.append([{**valid, field: value}])
    for records in invalid:
        try:
            validate_records(records)
        except ValueError:
            pass
        else:
            raise AssertionError('Ожидалась ошибка ValueError')


if __name__ == "__main__":
    test_empty()
    test_names_and_ids()
    test_status_and_statistics()
    test_invalid_records()
    print("Все проверки пройдены")
