from load_data import load_data

def total_sales(rows):
    total = 0

    for row in rows:
        total += float(row["total"])

    return total

def count_rows(rows):
    return len(rows)

def sales_by_product(rows):
    result = {}
    for row in rows:
        product = row["product"]
        result[product] = result.get(product, 0) + float(row["total"])
    return result