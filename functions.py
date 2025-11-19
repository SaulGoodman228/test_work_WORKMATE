import csv
from collections import defaultdict
from pathlib import Path

def parse_csv(csv_files:tuple) -> defaultdict:
    #Передавться в любом случае будет кортеж
    data = defaultdict(list)
    for file in csv_files:
        #Прочитаем все файлы
        with open(file, 'r',newline='') as f:
            reader = csv.DictReader(f)
            #Добавление новых значений в default dict
            for row in reader:
                pos = row['position']
                perf = float(row['performance'])
                data[pos].append(perf)
    #Думаю лучше будет разделить логику обработки значений и их сортировку
    return data

#Функция для посчета среднего и
def data_processing(data:dict) -> tuple:
    processed_data = list()
    for pos, prod in data.items():
        avg_prod = round(sum(prod)/len(prod),2)
        processed_data.append((pos,avg_prod))

    processed_data.sort(key = lambda x: x[1], reverse = True)
    return processed_data


#Так и не понял надо ли создавать отдельный файл или просто вывести в консоль данные в формате
#Пусть данные будут братся из созданного файла
def report_writer(data: tuple,report_path: str)->None:
    with open(report_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=('position','performance'))

        writer.writeheader()

        for row in data:
            writer.writerow({
                'position': row[0],
                'performance': row[1]
            })


from tabulate import tabulate



def table_print(path:str) -> None:
    # Читаем CSV
    data = []
    with open(path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append([row['position'], row['performance']])

    # Добавляем нумерацию строк
    data_with_index = [[i + 1] + row for i, row in enumerate(data)]

    # Заголовки
    headers = ['#', 'Position', 'Performance']

    # Печатаем таблицу
    print(tabulate(data_with_index, headers=headers, tablefmt='grid'))


#Проверка
if __name__ == '__main__':
    table_print('report.csv')


