
message = input().lower()

groups = ["abc", "def", "ghi", "jkl",
          "mno", "pqrs", "tuv", "wxyz"]

keypad = {}

for i in range(len(groups)):
    for j in range(len(groups[i])):
        keypad[groups[i][j]] = str(i + 2) * (j + 1)

result = []
total = 0
previous = ""

for ch in message:

    if ch == " ":
        code = "0"
        total += 1
        previous = ""

    else:
        code = keypad[ch]
        total += len(code)

        if previous == code[0]:
            total += 2

        previous = code[0]

    result.append(code)

print(" ".join(result))
print(total)
