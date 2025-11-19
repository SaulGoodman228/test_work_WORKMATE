import argparse
from functions import parse_csv, report_writer, data_processing, table_print
import pathlib


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f","--files",
                        type=str,
                        required=True,
                        nargs='+',
                        help="Путь до CSV файлов")
    parser.add_argument("-r","--report",
                        type=str,
                        required=True,
                        help="Имя файла для формирования отчета")

    args = parser.parse_args()
    return args


def main():
    args = parse_arguments()
    data = parse_csv(args.files)
    data_p = data_processing(data)
    path = pathlib.Path(__file__).resolve().parent.absolute() + f'{args.report}.csv'
    report_writer(data_p, path)


    table_print(f'{args.report}.csv')

if __name__ == '__main__':
    main()

'''
python3 main.py -f employees1.csv employees2.csv -r report
python3 main.py --files employees1.csv employees2.csv --report report
'''