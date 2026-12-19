
#M5P4: Appliance Warranty

#Input
appliance_name = input("Enter appliance name: ")
appliance_cost = float(input("Enter appliance cost: "))

#Process
if appliance_cost > 1000:
    warranty = appliance_cost * 0.10
else:
    warranty = appliance_cost * 0.05

total = appliance_cost + warranty

#Output
print("Appliance Name:", appliance_name)
print("Appliance Cost:", f"${appliance_cost:.2f}")
print("Warranty Cost:", f"${warranty:.2f}")
print("Total:", f"${total:.2f}")

