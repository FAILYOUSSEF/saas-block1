amount = int(input("Change due: "))

bills_50 = amount // 50
amount %= 50

bills_20 = amount // 20
amount %= 20

coins_10 = amount // 10
amount %= 10

coins_5 = amount // 5
amount %= 5

coins_2 = amount // 2
amount %= 2

coins_1 = amount // 1

print(f"50 bills: {bills_50}")
print(f"20-denomination bills: {bills_20}")
print(f"Pieces of 10: {coins_10}")
print(f"Pieces of 5: {coins_5}")
print(f"Pieces of 2: {coins_2}")
print(f"Pieces of 1: {coins_1}")