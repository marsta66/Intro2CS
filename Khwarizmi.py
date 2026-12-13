# part1
words = 100
days = 0

while words < 1000:
    days += 1
    forgotten = words * 0.02
    words = words - forgotten + 30

print("Days needed:", days)
print("Words known at the end:", round(words, 1))

#part2
prices = [2.5, 4.0, 12.0, 25.5, 31.0, 8.5]

total = 0
above_10 = 0

for price in prices:
    print("Price:", price)
    total += price
    if price > 10:
        above_10 += 1

average = total / len(prices)

print("Total:", round(total, 2))
print("Average:", round(average, 2))
print("Number of prices above 10:", above_10)

# part 3
Words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
Irregulars = {
    "child": "children",
    "mouse": "mice",
}
plurals = []

# Loop 1: Finds the right plural for every word using 4 rules, saves to plurals
for word in Words:
    if word in Irregulars:
        plural = Irregulars[word]
    elif word[-1] in "sxz" or word[-2:] in ["sh", "ch"]:
        plural = word + "es"
    elif word[-1] == "y" and word[-2] not in "aeiou":
        plural = word[:-1] + "ies"
    else:
        plural = word + "s"

    plurals.append(plural)

    vowels = 0 

 # Loop 2: Counts the number of vowels in the plural and prints the word, plural, and vowel count
    for letter in plural:
        if letter in "aeiou":
            vowels += 1
    print(f"{word} -> {plural} | vowels: {vowels}")

    print("Plurals list:", plurals)
# Loop 3: Counts the total length of plurals and how many plurals are needed to reach a total length of 30
total = 0
index = 0
needed = 0

while index < len(plurals) and total < 30:
    total += len(plurals[index])
    index += 1
    needed += 1
print("Total length:", total)
print("Plurals needed:", needed)