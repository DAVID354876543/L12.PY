def greet_customer():
    print("Welcome to the Lemonade Stand!")
    print("Fresh Lemonade made daily!")

greet_customer()

price_per_cup = float(input("Enter the price per cup of lemonade: $"))

cups_sold = int(input("Enter the number of cups sold: "))

def calculate_total(price, cups):
    total = price * cups
    return total

total = calculate_total(price_per_cup, cups_sold)

rounded_total = round(total, 2)
print(f"Total sales for the day: ${rounded_total}")


amount_paid = float(input("Enter the amount paid by the customer: $"))


def calculate_change(amount_paid, total):
    change = amount_paid - total
    return change

change_due = calculate_change(amount_paid, total)
rounded_change_due = round(change_due, 2)

def message(cups_sold):
    if cups_sold >= 5:
        print("Thank you for your purchase! You bought a lot of lemonade today!")
    else:
        print("Thank you for your purchase! Consider buying more lemonade next time.")

closing_message = message(cups_sold)

print("HERE IS YOUR RECEIPT:")
print()
print("===========LEMONADE STAND RECEIPT=================")
print(f"Price per cup: ${price_per_cup}")
print(f"Cups sold: {cups_sold}")    
print(f"Total sales: ${rounded_total}")
print(f"Amount paid: ${amount_paid}")
print(f"Change due: ${rounded_change_due}")