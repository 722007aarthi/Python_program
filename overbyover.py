
balls = input().split()
total = 0
wickets = 0
over_runs = 0
legal = 0
over = 1
for ball in balls:

    if ball == "Wd" or ball == "Nb":
        total += 1
        over_runs += 1

    else:
        legal += 1

        if ball == "W":
            wickets += 1
        else:
            total += int(ball)
            over_runs += int(ball)

    if legal == 6:
        print("Over", over, ":", over_runs, "runs, Score", str(total) + "/" + str(wickets))

        over += 1
        over_runs = 0
        legal = 0

if legal > 0:
    print("Over", over, "(", legal, "balls):", over_runs, "runs, Score", str(total) + "/" + str(wickets))
