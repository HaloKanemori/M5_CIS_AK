
#M5P2: Item Price

#Input
item = input("Enter item (A or B): ")
quantity = int(input("Enter quantity: "))

#Process
if item == "A":
    unit_price = 10.00
else:
    unit_price = 20.00

extended_price = quantity * unit_price

#Output
print("Item:", item)
print("Unit Price:", f"${unit_price:.2f}")
print("Extended Price:", f"${extended_price:.2f}")


