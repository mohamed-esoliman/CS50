# print("Hello World!")

# print("MY name is: ", end="")
# print("Mohamed")

# print("Hello", "world", sep="!")

# print('Hello "friend"')

# name = "Mohamed"
# print(f"Hello, {name}")

# name = name.strip()
# name = name.capitalize()
# name = name.title()

# name = name.strip().title()

# first, last = name.split(" ")

# x = float(input("Enter a floating point value: "))
# x = round(x)

# print(f"{x: ,}")

# m = float(input())
# n = float(input())

# o = m / n
# print(f"{o: .2f}")


# def main():
#     hello()
#     user = input("Enter your name:")
#     hello(user)


# def hello(name="world"):
#     print(f"Hello, {name}")


# main()


# def square(n):
#     return n * n
#     return pow(n, 2)


# if 1 < 2 < 3:
#     print(True)

# def is_even(n):
#     return True if n&2 == 0 else False

# def is_even(n):
#     return (n%2 == 0)

# name = input("Enter the name. ")

# match name:
#     case "Harry" | "Hermione" | "Ron":
#         print ("Gryffindor")
#     case "Draco":
#         print ("Slytherin")
#     case _:
#         print ("Who?")


# for _ in range(3):
#     print("anything")

# print("anything \n" * 3, end="")

# while True:
#     n = int(input("Enter the number: "))
#     if n > 0:
#         break

# students = {
#     "Harry": "Gryffindor",
#     "Hermione": "Gryffindor",
#     "Ron": "Gryffindor",
#     "Draco": "Slytherin",
# }

# for student in students:
#     print(student, ":", students[student])

# students = [
#     {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"}
#     {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"}
#     {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell Terrier"}
#     {"name": "Draco", "house": "Slytherin", "patronus": None}
# ]

# while True:
#     try:
#         num = int(input("Enter an integer number: "))

#     except ValueError:
#         print("This is not a valid number. Try again please!")

#     else:
#         print(f"Your number is {num}")
#         break

# return breaks out of loops


# def get_int():
#     while True:
#         try:
#             return int(input("Enter an integer number: "))
#         except ValueError:
#             pass

# import random

# random.choice()
# random.randint(1, 10)
# random.shuffle([])


# import statistics

# statistics.mean([])

# import sys

# print("Hello, my name is", sys.argv[1])
# sys.exit("I will exit now.")

# chars = ["a", "b", "c", "d", "e", "f"]
# for char in chars[1:]:
#     print(char)

# import cowsay
# cowsay.cow("Hello")

# import requests
# import sys
# import json

# if len(sys.argv) == 2:
#     response = requests.get(
#         "https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1]
#     )

#     o = response.json()
#     for result in o["results"]:
#         print(result["trackName"])

# else:
#     sys.exit("That is not what I expected.")

# if __name__ == "__main__":
#     main()

# PEP 08
# 4 spaces; no taps.

# def test_square():
#     for i in range (100):
#         try:
#             assert square(i) == i*2
#         except AssertionError:
#             print(f"{i} squared is not {square(i)}")


# pytest

# def square(n):
#     return n + n

# def test_square():
#     for i in range (5):
#         assert square(i) == i*2


# def test_positive:
#     assert square(2) == 4
#     assert square(3) == 9

# def test_negative:
#     assert square(-2) == 4
#     assert square(-3) == 9

# def test_zero:
#     assert square(0) == 0


# in console: pytest filename

# import pytest

# def test_str:
#     with pytest,raises(TypeError):
#         square("cat")

# To make python treat a folder as a package, we need to add an "__init__.py" file.

# names = []
# names.append("xxx")
# sorted_names = sorted(names)

# name = input("Enter your name: ")

# file = open("names.txt", "w")
# file.write(name)
# file.close()

# file = open("names.txt", "a")
# file.write(f"{name}\n")
# file.close()


# with open("file.txt") as file:
#     for line in file:
#         print(line[:-1])


# with open("names.txt", "a") as file:
#     file.write(f"{name}\n")

# with open("names.txt", "r") as file:
#     lines = file.readlines()

# for line in lines:
#     print("hello,", line.rstrip())


# with open("names.txt", "w") as file:
#     for line in file:
#         print("hello,", line.rstrip())

# names = sorted(names, reverse=True)

# names.csv


# Hermione, Gryffindor
# Draco, Slytherin
# Ron, Gryffindor
# Harry, Gryffindor


# students = []

# with open("names.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name" = name, "house" = house}
#         students.append(student)

# def get_name(student):
#     return student["name"]

# for student in sorted(students, key = get_name):
#     print(f"{student['name']} lives in {student['house']}")

# print(); print(); print()

# for student in sorted(students, key=lambda student: student["name"]):
#     print(f"{student['house']} is where {student['name']} lives.")


# import csv

# students = []

# with open("names.csv") as file:
#     reader = csv.reader(file)
#     for name, home in reader:
#         students.append({"name": name, "home": home})

# for student in sorted(students, key=lambda student: student["name"]):
#     print(f"{student['name']} live in {student['home']}")


# name, home
# Hermione, Gryffindor
# Draco, Slytherin
# Ron, Gryffindor
# Harry, Gryffindor

# import csv

# students = []

# with open("students.csv") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         students.append({"name": row["name"], "home": row["home"]})
# or:     students.append(row)

# for student in sorted(students, key=lambda student: student["name"]):
#     print(f"{student['name']} live in {student['home']}")


# import csv

# name = input("Enter the name: ")
# home = input("Enter the home")

# with open("students.csv", "a") as file:
#     writer = csv.DictWriter(file, fieldnames=["name", "home"])
#     writer.writerow({"name": name, "home": home})


# import sys
# from PIL import Image

# images = []

# for argument in sys.argv[1:]:
#     images.append(Image.open(argument))

# images[0].save(
#     "costumes.gif", save_all=True, append_images=[images[1]], duration=200, loop=0
# )

# Regular Expressions = regexes

# name.endswith("m")


# import re

# email = input("Enter your email address: ").strip()

# if re.search(r"^[^@]+@[^@]+\.edu$", email):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")

# or:

# if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.(edu | com | gov)$", email):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")

# or:

# if re.search(r"^\w+@(\w\.)?\w+\.edu$", email, re.IGNORECASE):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")


# if re.search(
#     r"^[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*@(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$",
#     email,
#     re.IGNORECASE,
# ):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")


# \d : decimal digit
# \D : not a decimal digit

# \s : whitespace character
# \S : not a whitespace character

# \w : word character (including numbers and underscore)
# \W: not a word character

# re.IGNORECASE
# re.MULTILINE
# re.DOTALL

# re.match()
# re.fullmatch()

# import re

# name = input("What is your name? ")

# matches = re.search(r"^(..*), ?(..*)$", name)

# if matches:
#     name = matches.group(2) + " " + matches.group(1)

# print(f"Hello, {name}")

# or:

# if matches := re.search(r"^(..*), ?(..*)$", name):
#     name = matches.group(2) + " " + matches.group(1)

# print(f"Hello, {name}")

# import re

# url = input("What is your URL?").strip()

# # username = url.replace("https://twitter.com/", "")
# # username = url.removeprefix("https://twitter.com/")

# username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)

# print(username)


# import re

# url = input("What is your URL?").strip()

# if matches := re.search(
#     r"(^(?:https?://)?(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE
# ):
#     print(f"Username is {matches.group(1)}")


# Tuple: (x, y, z): immutable

#################################
#################################
#################################
#############OOP#################
#################################
#################################


# class Student:
#     ...


# def main():
#     student = get_student()
#     print(f"Student {student.name} lives in {student.house}")


# def get_student():
#     student = Student()  # creating an object
#     student.name = input("Enter the name of the student: ")
#     student.house = input("Enter the house of the student: ")      # name and house are called attributes/instance variables
#     return student


# if __name__ == "__main__":
#     main()


# class Student:
#     def __init__(self, name, house, origin=None):  # dunder initiating function
#         if not name:
#             raise ValueError("name missing")
#         if house not in ["Glees", "Gaines"]:
#             raise ValueError("invalid house")
#         self.name = name
#         self.house = house

#     def __str__(self):
#         return f"{self.name} from {self.house}"


# def main():
#     student = get_student()
#     print(f"Student {student.name} lives in {student.house}.")
#     print(student)


# def get_student():
#     student = Student(
#         input("Enter the name of the student"),
#         input("Enter the house of the student: "),
#     )  # called the constructor line/function.
#     try:
#         return student
#     except ValueError:
#         ...


# if __name__ == "__main__":
#     main()


### Getter ans Setter Functions


# class Student:
#     def __init__(self, name, house):
#         self.name = name
#         self.house = house

#     def __str__(self):
#         return f"{self.name} from {self.house}"

#     # Getter function
#     @property
#     def house(self):
#         return self._house

#     # Setter function
#     @house.setter
#     def house(self, house):
#         if house not in ["Glees", "Gaines"]:
#             raise ValueError("Invalid house")
#         self._house = house

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     def name(self, name):
#         if not name:
#             raise ValueError("Missing Name")
#         self._name = name


# def main():
#     student = get_student()
#     print(f"Student {student.name} lives in {student.house}.")
#     print(student)


# def get_student():
#     student = Student(
#         input("Enter the name of the student"),
#         input("Enter the house of the student: "),
#     )  # called the constructor line/function.
#     try:
#         return student
#     except ValueError:
#         ...


# if __name__ == "__main__":
#     main()


# import random


# class Hat:
#     # class variable
#     houses = ["Glees", "Gaines"]

#     # class method
#     @classmethod
#     def sort(cls, name):
#         return random.choice(cls.houses)


# name = input("Enter the name of the student: ")
# print(f"Student {name} will live in {Hat.sort(name)}")


# class Student:
#     def __init__(self, name, house):
#         self.name = name
#         self.house = house

#     @classmethod
#     def get_student(cls):
#         name = input("Enter the name of the student: ")
#         house = input("Enter the house: ")
#         return cls(name, house)


# def main():
#     student = Student.get_student()
#     print(student)


# if __name__ == "__main__":
#     main()


# class Wizard:
#     def __init__(self, name):
#         if not name:
#             raise ValueError("missing name")
#         self.name = name

#     ...


# class Student(Wizard):
#     def __init__(self, name, house):
#         super().__init__(name)
#         self.house = house


# class Professor(Wizard):
#     def __init__(self, name, subject):
#         super().__init__(name)
#         self.subject = subject


# wizard = Wizard("Ahmed")
# student = Student("Mohamed", "Glees")
# professor = Professor("Watson", "CSCI 111")


# class Vault:
#     def __init__(self, galleons=0, sickles=0, knuts=0):
#         self.galleons = galleons
#         self.sickles = sickles
#         self.knuts = knuts

#     def __str__(self):
#         return (
#             f"Galleons: {self.galleons}, Sickles: {self.sickles}, Knuts: {self.knuts}."
#         )

#     def __add__(self, other):
#         return Vault(
#             self.galleons + other.galleons,
#             self.sickles + other.sickles,
#             self.knuts + other.knuts,
#         )


# def main():
#     Potter = Vault(100, 50, 25)
#     Weasley = Vault(25, 50, 100)
#     Total = Potter + Weasley

#     print(Potter)
#     print(Weasley)
#     print(Total)


# if __name__ == "__main__":
#     main()


########################################################################


# houses = set()
# houses.add()


# global balance
# balance += 50


# # type hints and function documentation (Doc Strings)

# def meows(n: int) -> str:
#     """
#     Meows n times.

#     :param n: number of times to mewo
#     :type n: int
#     :raise TypeError: if n is not an int
#     :return: A string of meows
#     :rtype: str
#     """
#     return "meow" * n

# # mypy is used to detect errors with data types using type hints


# # argparse

# import argparse

# parser = argparse.ArgumentParser(description = "Meow like a cat.")
# parser.add_argument("-n", default = 1, help = "number of times to meow.", type = int)
# args = parser.parse_args()

# for _ in range(args.n)
#     print("meow")


# # To unpack a list to be able to pass it through a function:
# *list
# total(*coins)

# #for dictionaries:
# **dict
# total(**coins)


# # to define a function with unknown number of arguments:
# def f(*args, **kwargs):
#     ################


# uppercased = map(str.upper, words)
# uppercased = [word.upper() for word in words]


# def is_gryffindor(student):
#     return student["house"] == "Gryffindor"

# fryffindors = filter (is_gryffindor, students)


# students = ["Mohamed", "Ahmed", "Mahmoud"]
# gryffindors = {student: "Gryffindor" for student in students}


# generators

# def sheep(n):
#     for i in range(n):
#         yield "sheep " * i

