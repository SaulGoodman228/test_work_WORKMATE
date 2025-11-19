import pytest
import argparse
from main import parse_arguments

# -----------------------
# Тест корректного парсинга
# -----------------------
def test_parse_arguments_valid(monkeypatch):
    # Подменяем sys.argv
    test_args = ["script.py", "-f", "file1.csv", "file2.csv", "-r", "report.csv"]
    monkeypatch.setattr("sys.argv", test_args)

    args = parse_arguments()

    assert args.files == ["file1.csv", "file2.csv"]
    assert args.report == "report.csv"

# -----------------------
# Тест с короткими ключами
# -----------------------
def test_parse_arguments_short_keys(monkeypatch):
    test_args = ["script.py", "--files", "file1.csv", "--report", "report.csv"]
    monkeypatch.setattr("sys.argv", test_args)

    args = parse_arguments()

    assert args.files == ["file1.csv"]
    assert args.report == "report.csv"

# -----------------------
# Тест отсутствия обязательного аргумента
# -----------------------
def test_parse_arguments_missing_files(monkeypatch):
    test_args = ["script.py", "-r", "report.csv"]
    monkeypatch.setattr("sys.argv", test_args)

    with pytest.raises(SystemExit) as e:  # argparse завершает работу через sys.exit
        parse_arguments()
    assert e.type == SystemExit
    assert e.value.code != 0

def test_parse_arguments_missing_report(monkeypatch):
    test_args = ["script.py", "-f", "file1.csv"]
    monkeypatch.setattr("sys.argv", test_args)

    with pytest.raises(SystemExit) as e:
        parse_arguments()
    assert e.type == SystemExit
    assert e.value.code != 0
