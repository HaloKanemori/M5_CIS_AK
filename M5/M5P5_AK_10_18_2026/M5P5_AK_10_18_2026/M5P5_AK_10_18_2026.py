
#M5P5: Income Tax Calc

#Input
lst_name = input("Enter last name: ")
dependents = int(input("Enter number of dependents: "))
gross_income = float(input("Enter gross income: "))

#Process
adjust_gross_income = gross_income - (dependents * 12000)

if adjust_gross_income > 50000:
    tax_rate = 0.20
else:
    tax_rate = 0.10

income_tax = adjust_gross_income * tax_rate

if income_tax < 0:
    income_tax = 100.00

#Output
print("Last Name:", lst_name)
print("Gross Income:", f"${gross_income:.2f}")
print("Number of Dependents:", dependents)
print("Adjusted Gross Income:", f"${adjust_gross_income:.2f}")
print("Income Tax:", f"${income_tax:.2f}")


#long words =(