
# ages["İsmail"] = 40
# print(ages["İsmail"])
# print(ages.get("İsmail"))
# if "Fatma" in ages:
#     print(ages["Fatma"])
# del ages["Fatma"]
# # print(ages)
#
# print("Fatma" in ages)

# fruits = ["elma", "armut", "elma",
#           "cilek", "kivi", "muz", "elma", "muz"]
#
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
#
# print(counts)

# def letterTable(text):
#     alphabet = "abcdefghijklmnoprstuvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("Enter a sentence: ")
# letterTable(sentence)

# def add_fruit(inventory, fruit, quantity = 0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print(new_inventory)
#
# print("strawberries" in new_inventory)
#
# add_fruit(new_inventory, "strawberries", 5)
# print(new_inventory)
# add_fruit(new_inventory, "bananas")
#
# print(new_inventory["strawberries"])

# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn",
#               "student" :  "swabbie",
#               "boy" :  "matey",
#               "madam" :  "proud beauty",
#               "professor" : "foul blaggart",
#               "hello" : "avast",
#               "students" : "swabbies"
#               }
#
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
# print(translator("hello there students"))

# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
# "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
# def average(scores):
#     total = 0
#     for score in scores:
#         total += score
#     return total / len(scores)
#
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def topStudent(grades):
#     best = None
#     for name in grades:
#         if best == None or average(grades[name]) > average(grades[best]):
#             best = name
#     return best
#
# def reportCard(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name, round(avg, 1), getGrade(avg))
#
#
# reportCard(grades)
# print("Best grade: ", topStudent(grades))
#
#
#
#
# def addScore(grades, name, score):
#     grades[name].append(score)
#
# ayse = grades["Ayşe"]
# addScore(grades, "Ayşe", 100)
# print(ayse)

# def readposint():
#     """Kullanıcıdan pozitif bir tam sayı alır."""
#     while True:
#         text = input("Pozitif bir tam sayı girin: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n, "pozitif değil, tekrar deneyin.")
#         except ValueError:
#             print(text, "bir tam sayı değil, tekrar deneyin.")
#
#
# number = readposint()
# print("Girdiğiniz sayı:", number)

[1, 2][5]