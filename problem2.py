def find_top_seller(products: dict, sales: dict) -> str:
    top_product = ""
    max_revenue = -1

    for product, price in products.items():
        revenue = price * sales[product]
        if revenue > max_revenue:
            max_revenue = revenue
            top_product = product

    return top_product