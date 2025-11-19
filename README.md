# Тестовое задание для Workmate

Файл functions.py:
- parse_csv - Считывает данные с .csv файла и записывает их в словарь
- data_processing - Считает в словаре среднее и сортирует его
- report_writer - записывает данные в .csv файл
- table_print - Считывает данные с файла и печатает их в консоль

Файл main.py - точка входа в программу. Записывает в аргументы 
флаги и использует функции из файла functions.py


Команды для запуска:
> python3 main.py -f employees1.csv employees2.csv -r report  
> python3 main.py --files employees1.csv employees2.csv --report report


Покрытие тестами - 94%   
> pytest . --cov   
Для запуска проверки