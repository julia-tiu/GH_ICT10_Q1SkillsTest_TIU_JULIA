import js

def process_order(event=None):
    # Get user information
    name = js.document.getElementById("name").value
    address = js.document.getElementById("address").value
    phone = js.document.getElementById("phone").value

    # Menu items with their prices
    items = [
        {"id": "item1", "name": "Tomahawk Steak", "price": 1500},
        {"id": "item2", "name": "Mixed Sashimi", "price": 1000},
        {"id": "item3", "name": "French Fries", "price": 300},
        {"id": "item4", "name": "Sparkling Water", "price": 100},
        {"id": "item5", "name": "Coke", "price": 60}
    ]

    order_details = []
    total_price = 0

    for item in items:
        checkbox = js.document.getElementById(item["id"])
        if checkbox.checked:
            order_details.append(f'{item["name"]} - ₱{item["price"]}')
            total_price += item["price"]

    receipt = (
        f"Receipt:<br>"
        f"Name: {name}<br>"
        f"Address: {address}<br>"
        f"Phone: {phone}<br><br>"
        f"Order Details:<br>" + "<br>".join(order_details) +
        f"<br><br>Total Price: ₱{total_price}"
    )

    js.document.getElementById("receipt").innerHTML = receipt