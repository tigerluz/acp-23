def greet_customer():
    print("Welcome to the Art Supplies Shop!")
    print("Everything you need to create something amazing.")

greet_customer()

item_name = input("Enter the item name: ")
price_per_item = float(input("Enter the price per item in dollars: "))
quantity = int(input("Enter the quantity: "))

tax_rate = 0.08

def calculate_subtotal(price, qty):
    subtotal = price * qty
    return subtotal

def calculate_tax(subtotal, rate):
    tax = subtotal * rate
    return tax

def calculate_total(subtotal, tax):
    total = subtotal + tax
    return total

subtotal = calculate_subtotal(price_per_item, quantity)
tax = calculate_tax(subtotal, tax_rate)
total = calculate_total(subtotal, tax)

rounded_subtotal = round(subtotal, 2)
rounded_tax = round(tax, 2)
rounded_total = round(total, 2)

amount_paid = float(input("Enter the amount paid by the customer: "))

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thank_you_message(qty):
    if qty >= 10:
        return "Wow, big order! Thanks so much for your support!"
    else:
        return "Thanks for shopping with us!"

closing_message = thank_you_message(quantity)

print("")
print("===== ART SUPPLIES BILL =====")
print(f"Item: {item_name}")
print(f"Price Per Item: ${price_per_item:.2f}")
print(f"Quantity: {quantity}")
print(f"Subtotal: ${rounded_subtotal:.2f}")
print(f"Tax (8%): ${rounded_tax:.2f}")
print(f"Total: ${rounded_total:.2f}")
print(f"Amount Paid: ${amount_paid:.2f}")
print(f"Change Due: ${rounded_change:.2f}")
print(closing_message)