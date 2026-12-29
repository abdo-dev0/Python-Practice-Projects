sales = {}
revenue_by_category = {}
QBcategory = {}


products = [
    ('Laptop', 'Electronics', 2, 800),
    ('Mouse', 'Accessories', 5, 20),
    ('Keyboard', 'Accessories', 3, 50),
    ('Monitor', 'Electronics', 2, 200),
    ('Laptop', 'Electronics', 4, 800)
]
max_quantity = 0
max_price = 0
max_quantity2 = 0
best_product = ''
for product,category,quantity,price in products:

    max_quantity += quantity

    price = quantity * price
    max_price = max_price + price

    if product in sales:
        sales[product] += quantity
    else:
        sales[product] = quantity


    if category in revenue_by_category:
        revenue_by_category[category] += price
    else:
        revenue_by_category[category] = price

    if product in QBcategory:
        QBcategory[product] = QBcategory[product] + quantity
    else:
        QBcategory[product] = quantity

    if QBcategory[product] > max_quantity2:
        max_quantity2 = QBcategory[product]
        best_product = product




print(max_quantity)
print(max_price)
print(sales)
print(revenue_by_category)
print(best_product)
