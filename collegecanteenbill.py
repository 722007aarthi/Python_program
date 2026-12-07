codes = input().upper().split()

menu = {
    "T": ["Tea", 10, 0],
    "C": ["Coffee", 15, 0],
    "S": ["Samosa", 12, 0],
    "V": ["Vada", 8, 0],
    "P": ["Puff", 20, 0]
}

invalid = 0
total = 0

for code in codes:
    if code in menu:
        menu[code][2] += 1
    else:
        invalid += 1

for code in menu:
    name = menu[code][0]
    price = menu[code][1]
    qty = menu[code][2]

    if qty > 0:
        amount = price * qty
        total += amount

        print(name, "x", qty, "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)