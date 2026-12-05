def format_coffee_order(order: str):

    menu = {
        "cold brew": 4.50,
        "oat latte": 5.00,
        "cappuccino": 4.75,
        "espresso": 3.00,
        "vanilla syrup": 0.75,
        "caramel drizzle": 0.60,
        "extra shot": 0.50,
        "oat milk": 0.75,
        "cream": 0.75
    }

    found_items = []
    total_price = 0.0

    order_lower = order.lower()

    for item, price in menu.items():
        if item in order_lower:
            found_items.append(item)
            total_price += price

    # message = " + ".join(found_items)
    # message += f": ${total_price:.2f}"

    items_str = " + ".join(found_items)
    
    # Retornamos a string final formatando o preço para ter 2 casas decimais (.2f)
    return f"{items_str}: ${total_price:.2f}"

    # return message
    
    
print(format_coffee_order("I'd like an oat latte with vanilla syrup and an extra shot please."))