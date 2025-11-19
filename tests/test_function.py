import pytest
import csv
import os
from collections import defaultdict
from main import parse_csv, data_processing, report_writer, table_print

# -----------------------
# Тест parse_csv
# -----------------------
def test_parse_csv(tmp_path):
    # Создадим временный CSV файл
    file1 = tmp_path / "file1.csv"
    file1.write_text("position,performance\nDeveloper,80\nManager,90\nDeveloper,70\n")

    file2 = tmp_path / "file2.csv"
    file2.write_text("position,performance\nManager,85\nTester,75\n")

    data = parse_csv((file1, file2))

    # Проверяем тип
    assert isinstance(data, defaultdict)

    # Проверяем ключи
    assert set(data.keys()) == {"Developer", "Manager", "Tester"}

    # Проверяем значения
    assert data["Developer"] == [80.0, 70.0]
    assert data["Manager"] == [90.0, 85.0]
    assert data["Tester"] == [75.0]

# -----------------------
# Тест data_processing
# -----------------------
def test_data_processing():
    data = {
        "Developer": [80.0, 70.0],
        "Manager": [90.0, 85.0],
        "Tester": [75.0]
    }

    result = data_processing(data)

    # Проверяем порядок (по убыванию среднего)
    assert result[0] == ("Manager", 87.5)
    assert result[1] == ("Developer", 75.0)
    assert result[2] == ("Tester", 75.0)

# -----------------------
# Тест report_writer
# -----------------------
def test_report_writer(tmp_path):
    report_file = tmp_path / "report.csv"
    data = [("Developer", 75.0), ("Manager", 87.5), ("Tester", 75.0)]

    report_writer(data, report_file.absolute())

    # Проверяем, что файл создан
    assert report_file.exists()

    # Проверяем содержимое
    with open(report_file, "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert rows[0]["position"] == "Developer"
        assert float(rows[0]["performance"]) == 75.0
        assert rows[1]["position"] == "Manager"
        assert float(rows[1]["performance"]) == 87.5

# -----------------------
# Тест table_print
# -----------------------
def test_table_print(tmp_path, capsys):
    # Создаем временный CSV
    report_file = tmp_path / "report.csv"
    report_file.write_text("position,performance\nDeveloper,75.0\nManager,87.5\nTester,75.0\n")

    # Вызываем функцию
    table_print(report_file)

    # Ловим вывод
    captured = capsys.readouterr()
    assert "Developer" in captured.out
    assert "Manager" in captured.out
    assert "Tester" in captured.out
    assert "#" in captured.out
    assert "Performance" in captured.out
