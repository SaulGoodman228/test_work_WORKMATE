import argparse
from functions import parse_csv, report

def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f","--files",
                        type=str,
                        required=True,
                        nargs='+',
                        help="Путь до CSV файла")

    parser.add_argument("-r","--report",
                        type=str,
                        required=True,
                        help="Путь для формирования отчета")

    args = parser.parse_args()
    return parser.parse_args()

def main():
    args = parse_arguments()
    files = parse_csv(args.files)
    rep = report(args.report)
    print(f'{files}, {rep}')

if __name__ == "__main__":
    main()