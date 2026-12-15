import csv

def load_data(file_name):
    rows = []

    with open(file_name, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append(row)

    return rows