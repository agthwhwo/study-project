from load_data import load_data

def total_sales(rows):
    total = 0

    for row in rows:
        total += float(row["total"])

    return total

def count_rows(rows):
    return len(rows)
