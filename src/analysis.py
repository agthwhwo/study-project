from load_data import load_data
import numpy as np
import matplotlib.pyplot as plt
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
    
    
print('\nNUMPY блок:\n')
values = np.array([float(row["total"]) for row in rows])

print(f"Форма массива: {values.shape}")
print(f"Среднее и максимум: {values.mean()} {values.max()}")

above_average = values[values > values.mean()]
print(f"Значений выше среднего: {len(above_average)}")

table = np.array([
    [float(row["unit_price"]), int(row["quantity"])]
    for row in rows
])

print(f"Форма таблицы: {table.shape}")
print(f"Первые три строки:\n {table[:3, :2]}")

months = sorted(month_totals)
monthly_values = [month_totals[month] for month in months]

fig, ax = plt.subplots()
ax.plot(months, monthly_values, marker="o")
ax.set_title("Выручка по месяцам")
ax.set_xlabel("Месяц")
ax.set_ylabel("Выручка")
fig.savefig("charts/by_month.png", dpi=160, bbox_inches="tight")
plt.close(fig)

products = list(product_totals.keys())
product_values = list(product_totals.values())

fig, ax = plt.subplots()
ax.bar(products, product_values)
ax.set_title("Выручка по товарам")
ax.set_xlabel("Товар")
ax.set_ylabel("Выручка")
ax.set_ylim(bottom=0)
plt.xticks(rotation=45, ha="right")
fig.savefig("charts/by_product.png", dpi=160, bbox_inches="tight")
plt.close(fig)


totals = [float(row["total"]) for row in rows]

fig, ax = plt.subplots()
ax.hist(totals, bins=10)
ax.set_title("Распределение сумм заказов")
ax.set_xlabel("Сумма заказа")
ax.set_ylabel("Количество заказов")
fig.savefig("charts/sales_histogram.png", dpi=160, bbox_inches="tight")
plt.close(fig)


prices = [float(row["unit_price"]) for row in rows]
quantities = [int(row["quantity"]) for row in rows]

fig, ax = plt.subplots()
ax.scatter(prices, quantities)
ax.set_title("Цена и количество товара")
ax.set_xlabel("Цена за единицу")
ax.set_ylabel("Количество")
fig.savefig("charts/price_quantity.png", dpi=160, bbox_inches="tight")
plt.close(fig)