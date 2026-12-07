"""Behavioral tests for Unit 41. Run with python -m pytest -q."""
import copy
import pytest
import ea_rit as app


@pytest.fixture(autouse=True)
def reset_records():
    app.games_records.clear()
    yield
    app.games_records.clear()


@pytest.fixture
def records():
    return [
        dict(name='Fifa', platform='PC', date='12-15-2022', cost=49.99),
        dict(name='Fifa', platform='XBOX', date='12-12-2023', cost=50.99),
        dict(name='Madden', platform='PC', date='01-01-2024', cost=39.99),
    ]


def supply(monkeypatch, *values):
    answers = iter(values)
    def read(prompt=''):
        try:
            return next(answers)
        except StopIteration:
            pytest.fail('Program requested unexpected additional input.')
    monkeypatch.setattr('builtins.input', read)


def test_display_menu(capsys):
    app.display_menu()
    output = capsys.readouterr().out.lower()
    for item in ('1. create a new sale', '2. remove a record', '3. show all sales', '4. filter sale by platform', '5. exit'):
        assert item in output


@pytest.mark.parametrize('choice', ['1', '2', '3', '4', '5'])
def test_menu_selection(monkeypatch, choice):
    supply(monkeypatch, choice)
    assert app.menu_selection() == int(choice)


def test_menu_selection_invalid(monkeypatch, capsys):
    supply(monkeypatch, 'abc', '0', '6', '3')
    assert app.menu_selection() == 3
    assert 'invalid' in capsys.readouterr().out.lower()


@pytest.mark.parametrize('date', ['12-15-2022', '01-01-2024', '99-99-0000'])
def test_valid_date(date):
    assert app.is_valid_date(date) is True


@pytest.mark.parametrize('date', ['', '1-01-2024', '01-1-2024', '01/01/2024', '01-01-24', 'aa-bb-cccc', '01-01-2024extra', ' 01-01-2024'])
def test_invalid_date(date):
    assert app.is_valid_date(date) is False


def test_create_sale(monkeypatch, capsys, records):
    app.games_records.append(records[0])
    supply(monkeypatch, 'Madden', 'PC', '01-01-2024', '39.99')
    app.create_sale()
    assert app.games_records == [records[0], records[2]]
    assert capsys.readouterr().out.strip(), 'Expected a confirmation message.'


def test_create_sale_reprompts_date(monkeypatch, records):
    supply(monkeypatch, 'Fifa', 'PC', 'bad', '12/15/2022', '12-15-2022', '49.99')
    app.create_sale()
    assert app.games_records == [records[0]]


def test_create_sale_invalid_cost_not_reprompted(monkeypatch):
    supply(monkeypatch, 'Fifa', 'PC', '12-15-2022', 'bad')
    try:
        app.create_sale()
    except ValueError:
        pass
    assert app.games_records == []


def test_remove_record(monkeypatch, records):
    app.games_records.extend(records)
    supply(monkeypatch, 'Fifa', 'XBOX')
    app.remove_record()
    assert app.games_records == [records[0], records[2]]


@pytest.mark.parametrize('name,platform', [('Fifa', 'PS5'), ('Unknown', 'PC')])
def test_remove_missing(monkeypatch, capsys, records, name, platform):
    app.games_records.extend(records)
    supply(monkeypatch, name, platform)
    app.remove_record()
    assert app.games_records == records
    assert capsys.readouterr().out.strip(), 'Expected a not-found message.'


def test_remove_empty(monkeypatch, capsys):
    supply(monkeypatch, 'Fifa', 'PC')
    app.remove_record()
    assert not app.games_records
    assert capsys.readouterr().out.strip()


def test_show_sales(records, capsys):
    app.games_records.extend(records)
    app.show_sales()
    output = capsys.readouterr().out
    for record in records:
        for value in record.values():
            assert str(value) in output
    assert app.games_records == records


def test_show_sales_empty(capsys):
    app.show_sales()
    assert 'the list is currently empty' in capsys.readouterr().out.lower()


@pytest.mark.parametrize('target,indices', [('PC', [0, 2]), ('XBOX', [1]), ('PS5', [])])
def test_recursive_filter(records, target, indices):
    app.games_records.extend(copy.deepcopy(records))
    filtered = []
    app.filter_by_platform_rec(app.games_records, target, filtered)
    assert filtered == [records[i] for i in indices]
    assert app.games_records == records


def test_recursive_filter_empty():
    filtered = []
    app.filter_by_platform_rec([], 'PC', filtered)
    assert filtered == []


def test_recursive_filter_accumulator(records):
    filtered = [records[1]]
    app.filter_by_platform_rec(records, 'PC', filtered)
    assert filtered == [records[1], records[0], records[2]]


def test_filter_by_platform(monkeypatch, capsys, records):
    app.games_records.extend(records)
    supply(monkeypatch, 'PC')
    app.filter_by_platform()
    output = capsys.readouterr().out
    assert 'Fifa' in output and 'Madden' in output
    assert '49.99' in output and '39.99' in output
    assert '50.99' not in output
    assert app.games_records == records


def test_filter_no_matches(monkeypatch, capsys, records):
    app.games_records.extend(records)
    supply(monkeypatch, 'PS5')
    app.filter_by_platform()
    output = capsys.readouterr().out
    assert 'Fifa' not in output and 'Madden' not in output
    assert app.games_records == records


def test_main_dispatch(monkeypatch, capsys):
    calls = []
    choices = iter([1, 2, 3, 4, 5])
    monkeypatch.setattr(app, 'menu_selection', lambda: next(choices))
    for name in ('create_sale', 'remove_record', 'show_sales', 'filter_by_platform'):
        monkeypatch.setattr(app, name, lambda name=name: calls.append(name))
    app.main()
    assert calls == ['create_sale', 'remove_record', 'show_sales', 'filter_by_platform']
    assert capsys.readouterr().out.strip(), 'Expected an exit message.'


def test_main_exception(monkeypatch, capsys):
    choices = iter([1, 5])
    monkeypatch.setattr(app, 'menu_selection', lambda: next(choices))
    def invalid_action():
        raise ValueError('Invalid cost')
    monkeypatch.setattr(app, 'create_sale', invalid_action)
    app.main()
    assert 'Invalid action!' in capsys.readouterr().out
