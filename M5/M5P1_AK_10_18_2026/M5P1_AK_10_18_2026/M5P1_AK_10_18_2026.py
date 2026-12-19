
#M5P1: Quantity Unit Tax

#Input
quantity = int(input("Enter quantity: "))

#Process
if quantity >= 1000:
    unit_price = 3.00
else:
    unit_price = 5.00

extended_price = quantity * unit_price
tax = extended_price * 0.07
total = extended_price + tax

#Output
print("Quantity:", quantity)
print("Unit Price:", f"${unit_price:.2f}")
print("Extended Price:", f"${extended_price:.2f}")
print("Tax:", f"${tax:.2f}")
print("Total:", f"${total:.2f}")


#This feels so weird. I miss my {}.
