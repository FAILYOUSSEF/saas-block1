item = input("item:")
price = float(input("price:"))
quantity = int(input("quanitity:"))
Discount = int(input("discount percentage:"))
Total = price * quantity
D = Total*(Discount/100)
Pay = Total-D

print (f"{quantity} x {item}")

print (f"Total:{Total} DH ")

print (f"Discount: {D} DH")

print (f"To pay {Pay}DH")