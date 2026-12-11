
from pyscript import document

try:
    # Ask the user for the price and quantity
    price = float(input("Enter the price of one item: ₱"))
    quantity = int(input("Enter the quantity: "))

    # Check if the quantity is valid
    if quantity <= 0:
        print("Quantity must be at least 1.")

    else:
        # Calculate the total price
        total = price * quantity

        # Apply the appropriate discount
        if total >= 200:
            total = total - (total * 0.10)
            print("You received a 10% discount!")

        elif total >= 100:
            total = total - (total * 0.05)
            print("You received a 5% discount!")

        else:
            print("No discount applied.")

        # Display the final total
        print("Final total: ₱", round(total, 2))

except ValueError:
    # Handle inputs that are not valid numbers
    print("Please enter numbers only.")
