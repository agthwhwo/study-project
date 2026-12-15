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

def best_product(rows):
    totals = sales_by_product(rows)

    best_name = ""
    best_total = 0

    for product in totals:
        if totals[product] > best_total:
            best_name = product
            best_total = totals[product]

    return best_name

def sales_by_month(rows):
    result = {}
    for row in rows:
        month = row["date"][:7]
        result[month] = result.get(month, 0) + float(row["total"])
    return result

def sales_by_region(rows, region):
    total = 0
    for row in rows:
        if row["region"] == region:
            total += float(row["total"])
    return total



def average_calculated_sales(rows):
    total = 0
    for row in rows:
        total += float(row["unit_price"]) * int(row["quantity"])
    return total / len(rows)