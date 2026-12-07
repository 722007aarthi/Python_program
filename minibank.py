n = int(input())

accounts = {}

for i in range(n):
    data = input().split()

    command = data[0]

    if command == "OPEN":
        name = data[1]
        amount = int(data[2])

        if name not in accounts and amount >= 500:
            accounts[name] = amount
            print(name, "OPENED", amount)
        else:
            print(name, "CANNOT OPEN")

    elif command == "DEPOSIT":
        name = data[1]
        amount = int(data[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        else:
            accounts[name] += amount
            print(name, "BALANCE", accounts[name])

    elif command == "WITHDRAW":
        name = data[1]
        amount = int(data[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        elif accounts[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            accounts[name] -= amount
            print(name, "BALANCE", accounts[name])

    elif command == "TRANSFER":
        sender = data[1]
        receiver = data[2]
        amount = int(data[3])

        if sender not in accounts:
            print(sender, "NO ACCOUNT")
        elif receiver not in accounts:
            print(receiver, "NO ACCOUNT")
        elif accounts[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            accounts[sender] -= amount
            accounts[receiver] += amount

            print(sender, "SENT", amount, "TO", receiver)

print("Final Balances:")

for name in sorted(accounts):
    print(name, accounts[name])