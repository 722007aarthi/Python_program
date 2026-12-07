p = int(input())
n = int(input())
words = input().split()

seen = []
longest = ""
lost = False

for i in range(n):

    word = words[i]
    small = word.lower()

    if len(word) < 3:
        reason = "TOO SHORT"

    elif i > 0 and small[0] != words[i-1].lower()[-1]:
        reason = "WRONG START"

    elif small in seen:
        reason = "REPEATED"

    else:
        reason = ""

    if reason != "":
        player = (i % p) + 1
        print("Player", player, "loses at turn", i + 1, ":", reason)
        lost = True
        break

    seen.append(small)

    if len(word) > len(longest):
        longest = word

if lost == False:
    print("No one lost. Longest word:", longest)
