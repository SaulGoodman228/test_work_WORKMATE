import csv

def parse_csv(csv_files):
    for file in csv_files:
        with open(file, 'r',newline='') as f:
            reader = csv.reader(f)

def report(report_name):
    return report_name