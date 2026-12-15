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

rows = load_data("data/sample-sales.csv")

product_totals = sales_by_product(rows)
month_totals = sales_by_month(rows)

answers = []
answers.append(f"Строк в файле: {count_rows(rows)}")
answers.append(f"Общая выручка: {total_sales(rows):.2f}")
answers.append(f"Самый доходный товар: {best_product(rows)}")

answers.append("Выручка по товарам:")
for product, amount in product_totals.items():
    answers.append(f"{product}: {amount:.2f}")

answers.append("Выручка по месяцам:")
for month, amount in sorted(month_totals.items()):
    answers.append(f"{month}: {amount:.2f}")

answers.append(f"Выручка в регионе North: {sales_by_region(rows, 'North'):.2f}")
answers.append(f"Выручка в регионе South: {sales_by_region(rows, 'South'):.2f}")
answers.append(
    f"Среднее по формуле цена x количество: "
    f"{average_calculated_sales(rows):.2f}"
)

for line in answers:
    print(line)

with open("results/answers.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(answers))