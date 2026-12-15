from load_data import load_data

def total_sales(rows):
    total = 0

    for row in rows:
        total += float(row["total"])

    return total


d = load_data('data/sample-sales.csv')
print(total_sales(d))