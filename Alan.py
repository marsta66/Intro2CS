age = 10
if age <= 12:
    print("Child ticket")
else:
    print("Adult ticket")
is_student = False
if is_student:
    print("Student discount")
day = "Mon"
if day == "Sat":
    print("Weekend price")
else:
    print("Weekday price")

# Greeting machine
    language = "arabic"
if language == "English":
    print("Hello")
elif language == "Polish":
    print("Cześć")
elif language == "Spanish":
    print("Hola")
elif language == "German":
    print("Hallo")
elif language == "Portuguese":
    print("Oi")
else:
    print("I don't know this language yet")

#Plural Machine

irregulars = {
    "man":"men",
    "woman":"women"
}
word = "chair"

if word in irregulars:
    print(irregulars[word])
elif word[-1] in "sxz":
    print(word + "es")
elif word[-1] == "y" and word[-2] not in "aeiou":
    print(word[:-1] +"ies")
else:
    print(word + "s")