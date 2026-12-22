import string
thing = ""
key = [18, 1, -19, 17, 2, 7, -18, 5, 13, -17, -9, 13, 7, -20, 17, 7]
alphabet = list(string.ascii_lowercase)
alphabet.append(" ")
number = 0
for i in key:
    number += i
    thing += alphabet[number]

print(thing)