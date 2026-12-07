n = int(input())

parking = {}
total = 0

for i in range(n):
    action, car, time = input().split()

    hour, minute = map(int, time.split(":"))
    current = hour * 60 + minute

    if action == "IN":

        if car in parking:
            print(car, "ALREADY INSIDE")
        else:
            parking[car] = current

    else:

        if car not in parking:
            print(car, "NOT FOUND")

        else:
            duration = current - parking[car]

            if duration <= 60:
                fee = 20
            else:
                extra = duration - 60
                fee = 20 + ((extra + 59) // 60) * 10

            print(car, "paid", fee, "for", duration, "min")

            total += fee
            del parking[car]

print("Still inside:", len(parking))
print("Collected:", total)