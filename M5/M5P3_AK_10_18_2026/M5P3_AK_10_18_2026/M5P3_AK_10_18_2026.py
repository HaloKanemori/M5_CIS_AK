
#M5P3: Book Order & Ship

#Input
number_books = int(input("Enter number of books: "))
cost_per_book = float(input("Enter cost per book: "))

#rocess
order_total = number_books * cost_per_book

if order_total > 50.00:
    shipping = 0.00
else:
    shipping = 25.00

#Output
print("Order Total:", f"${order_total:.2f}")
print("Shipping Charge:", f"${shipping:.2f}")

