bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid by the customer: "))
due = bill - paid

if due > 0:
    print("Customer still needs to pay:", due)
else :
    print("Payment complete! No due amount")
