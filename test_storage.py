from pathlib import Path


from tempfile import TemporaryDirectory


from storage import load_records, save_records


def test_round_trip():
    records = [dict(id=7, title='Этюд', category='пиано', amount=12, completed=True)]
    with TemporaryDirectory() as folder:
        path = Path(folder) / 'data.json'
        try:
            load_records(path)
        except FileNotFoundError:
            pass
        else:
            raise AssertionError('Ожидалась ошибка FileNotFoundError')
        save_records(path, records)
        assert load_records(path) == records
        assert 'Этюд' in path.read_text(encoding='utf-8')


def test_bad_input_is_preserved():
    with TemporaryDirectory() as folder:
        path = Path(folder) / 'data.json'
        for raw in (b'{', b'\xff', b'{}'):
            path.write_bytes(raw)
            try:
                load_records(path)
            except ValueError:
                pass
            else:
                raise AssertionError('Ожидалась ошибка ValueError')
            assert path.read_bytes() == raw


def test_save_failure():
    with TemporaryDirectory() as folder:
        try:
            save_records(Path(folder), [])
        except OSError:
            pass
        else:
            raise AssertionError('Ожидалась ошибка OSError')


if __name__ == "__main__":
    test_round_trip()
    test_bad_input_is_preserved()
    test_save_failure()
    print("Все проверки пройдены")
