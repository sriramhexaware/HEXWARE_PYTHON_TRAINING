
import csv
from collections import Counter
from itertools import groupby
from datetime import datetime
from statistics import mean


def read_sales():
    sales = []

    with open("sales.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["price"] = float(row["price"])
            row["quantity"] = int(row["quantity"])
            row["order_date"] = datetime.strptime(
                row["order_date"], "%Y-%m-%d"
            )

            sales.append(row)

    return sales


def revenue_per_category(sales):
    revenue = Counter()

    for order in sales:
        revenue[order["category"]] += (
            order["price"] * order["quantity"]
        )

    return revenue


def top_n_customers(sales, n):
    customer_revenue = Counter()

    for order in sales:
        customer_revenue[order["customer"]] += (
            order["price"] * order["quantity"]
        )

    return customer_revenue.most_common(n)


def partition_orders(sales):
    high = [
        order for order in sales
        if order["price"] * order["quantity"] >= 10000
    ]

    low = [
        order for order in sales
        if order["price"] * order["quantity"] < 10000
    ]

    return high, low


def month_wise_sales(sales):
    sorted_sales = sorted(
        sales,
        key=lambda order: order["order_date"].month
    )

    monthly_sales = {}

    for month, orders in groupby(
        sorted_sales,
        key=lambda order: order["order_date"].month
    ):
        monthly_sales[month] = sum(
            order["price"] * order["quantity"]
            for order in orders
        )

    return monthly_sales


def repeat_customers(sales):
    customer_orders = Counter(
        order["customer"] for order in sales
    )

    return {
        customer: count
        for customer, count in customer_orders.items()
        if count > 1
    }


def average_basket(sales):
    return mean(
        order["price"] * order["quantity"]
        for order in sales
    )


def region_city_orders(sales):
    return {
        region: {
            city: sum(
                1 for order in sales
                if order["region"] == region
                and order["city"] == city
            )
            for city in sorted({
                order["city"]
                for order in sales
                if order["region"] == region
            })
        }
        for region in sorted({
            order["region"] for order in sales
        })
    }


if __name__ == "__main__":
    sales = read_sales()

    print("REGION-WISE CITY ORDER COUNT")

    result = region_city_orders(sales)

    for region, cities in result.items():
        print(region, cities)
