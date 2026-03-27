
# x = 2
# y = 3
# print("here we come")


# # formating text (.format)

# txt = "For only {price:.2f} dollars!"

# print(txt.format(price=49))

# price = 45
# txt = f"For only {price:.2f} dollars!"

# print(txt)

# x = "hello"
# y = 14
# print(bool(x))
# print(bool(y))
# print(a := 5)

# Membership operator
# fruit = ["banana", "pear", "orange"]
# print("banana" in fruit)
# print("pineapple" not in fruit)
# print(" ")
# for fruits in range(6, 10):
#     print(fruits)

# List
teams = list(("Man U", "Chelsea", "Real Madrid", "Barcelona"))

# ghana = ["kotoko", "Hearts of Oak", "Medeama"]
# it's to insert a value without replacing existing value
# teams.insert(2, "Liverpool")
# teams.append("Man City")  # this adds an item to the end of a list
# teams.extend(ghana)  # this adds one list to the other
# teams.remove("kotoko")
# teams.pop(0)  # removes a specific index item in a list
# del teams[2]  # this removes a specific index
# # del teams  # this deletes the entire list
# teams.clear()  # This clears the content of the list
# print(teams)

# x = teams.index("Chelsea")
# print(x)


# for x in teams:
#     print(x)

# print(" 1")
# for i in range(len(teams)):
#     print(teams[i])
# print("2")
# a = 0
# while a < len(teams):
#     print(teams[a])
#     a = a + 1
# print("3")


# # Looping using list comprehension
# [print(x) for x in teams]

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []
# newlist.extend(fruits)
# print(newlist)
# print("")
# for x in fruits:
#     if "a" in x:
#         newlist.append(x)

# print(newlist)

# fruits = ["apple", "Banana", "Mango", "cherry", "kiwi"]
# newlist = [x for x in fruits if "a" in x]
# condition is optional
# newlist = [x for x in fruits]
# the key is to indicate the direction of sorting
# whether by upper or lowercase letters
# fruits.reverse()
# newlist.sort(key=str.lower, reverse=True)
# print(fruits)
# print(newlist)


# sorting list
# print("")
# numbers = [100, 50, 55, 34, 99]
# numbers.sort(reverse=True)
# print(numbers)

# Copying list
# thislist = [2, 43, 16, 7, 8]
# mylist = thislist.copy()
# mylist.sort()
# print(mylist)

# listing method
# thislist = [2, 43, 16, 7, 8]
# mylist = list(thislist)
# mylist.sort()
# print(mylist)

# copy of list with slice operator
# thislist = [2, 43, 16, 7, 8]
# mylist = thislist[:]
# mylist.sort()
# print(mylist)

# join list
# thislist = [2, 43, 16, 7, 8]
# mylist = ["a", "b", "z", "q"]


# totalList = thislist + mylist

# print(totalList)

# append method
# for x in thislist:
#     mylist.append(x)

# print(mylist)

# Extend method
# thislist.extend(mylist)
# print(thislist)


# Tuples
# thistuple = ("apple", "banana", "cherry")
# x = len(thistuple)
# print(thistuple)
# print("This is the length of this tuple: " + str(x))

# newtuple = ("Rice",)
# print(type(newtuple))


# tuples are unchangeable but can be done by converting it
# into a list
# tuplelist = ("apple", "banana", "cherry")
# x = list(tuplelist)
# x[1] = "Pear"
# tuplelist = tuple(x)
# print(tuplelist)

# Adding tuples to tuples
# tuplelist = ("apple", "banana", "cherry")
# nexttuple = ("orange",)
# tuplelist += nexttuple
# del tuplelist # this will delete the tuple
# print(tuplelist)


# unpacking tuples
# fruits = ("apple", "banana", "cherry")
# (x, y, z) = fruits
# print(x)
# print(y)
# print(z)
# for x in fruits:
#     if "a" in x:
#         print(x)

# using asterisk * when the values are more than the variable
# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
# x, *y, z = fruits
# print(x)
# print(y)
# print(z)


# Loop Through the Index Numbers
# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
# for i in range(len(fruits)):
#     print(fruits[i] + " fruit")

# i = 0
# while i < len(fruits):
#     print(fruits[i])
#     i = i + 1

# print("")
# x = fruits.index("apple")
# y = fruits.count("apple")
# print(x)
# print(y)


# python set
# fruits = {"apple", "banana", "apple", "strawberry", "raspberry"}
# print(fruits)
# print(" ")
# for x in fruits:
#     print(x)

# print("banana" in fruits)
# print("bana" in fruits)

# Adding set items
# fruits = {"apple", "banana", "apple", "strawberry"}
# tropical = {"pineapple", "mango", "papaya"}
# fruits.add("orange")
# print(fruits)

# fruits.update(tropical)
# print(fruits)

# Removing set items
# fruits = {"apple", "banana", "strawberry"}
# fruits.remove("apple") #this removes the item apple
# fruits.discard("banana") #this also removes the item banana
# print(fruits)
# x = fruits.pop()  # this will delete a random item
# print(x)
# print(fruits)
# fruits.clear() # this clear all the items in the set and returns (set())
# print(fruits)
# del fruits  # the del keyword will delete the set completely
# print(fruits)

# looping through sets
# fruits = list({"apple", "banana", "strawberry"})
# for x in fruits:
#     print(x)
# print("")
# i = 0
# while i < len(fruits):
#     print(fruits[i])
#     i = i + 1


# Join sets
# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# # set3 = set1.union(set2)  # this joins 2 sets together
# # print(set3)

# set4 = set1 | set2
# print(set4)

# multiple sets
# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1.union(set2, set3, set4)
# print(myset)
# print("")
# myset1 = set1 | set2 | set3 | set4
# print(myset1)


# intersection only keeps the matching items in both sets
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.intersection(set2)
# print(set3)

# print("")
# set4 = set1 & set2  # this is another way of writing intersection
# print(set4)

# intersection_update
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set1.intersection_update(set2)
# print(set1)

# Difference (this only keeps what's not in the other set)
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.difference(set2)
# print(set3)

# # this minus (-) is an alternative to the difference keyword
# set4 = set1 - set2
# print(set4)

# Difference_update
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set1.difference_update(set2)
# print(set1)

# symmetric differences (this method will keep only the elements that are NOT present in both sets.)
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.symmetric_difference(set2)
# print(set3)
# print("")
# set4 = set1 ^ set2
# print(set4)
# print("")

# set1.symmetric_difference_update(set2)
# print(set1)

# Frozenset
# x = frozenset({"apple",  "banana", "cherry"})
# print(x)


# Python Dictionary
# Cars = {
#     "Brand": "Benz",
#     "Model": "GLE",
#     "Year": "2025"
# }
# print(Cars)
# print(Cars["Brand"] + " " + Cars["Model"])
# print(len(Cars))

# # using the dictionary constructor
# laptops = dict(name="Dell", year=2024, model="Dell Vostrous")
# print(laptops["name"])
# print(laptops.get("year"))  # Gets a particular value using the key
# print(laptops.keys())  # returns all the keys in the dictionary
# laptops["color"] = "Ash"  # add an item to the dictionary
# print(laptops)
# x = laptops.values()  # returns the values of the dictionary
# print(x)
# y = laptops.items() # returns the key and value pair
# print(y)
# if "name" in laptops:
#     print("The name exists")

# laptops["year"] = 2026  # changing a value of a particular
# print(laptops)
# laptops.update({"model": "HP"})  # updating a value
# print(laptops)
# laptops.pop("model")  # this removes a particular key and value
# print(laptops)
# laptops.popitem()  # this will remove a random item or the last item
# print(laptops)
# del laptops["name"] # this will delete an item as well
# del laptops # this will delete the whole dictionary
# print(laptops)
# laptops.clear() #this will clear all the items in the dictionary
# print(laptops)

# Looping through a dictionary
# for x in laptops:
#     print(x)  # this will print the keys only
# print("")
# for x in laptops:
#     print(laptops[x])      # this will print the values only
# print("")
# for x in laptops.values():
#     print(x)
# print("")
# for x in laptops.keys():
#     print(x)
# print("")
# for x, y in laptops.items():
#     print(str(x) + " : " + str(y))


# Copying a dictionary
# thisdict = {
#     "brand": "Toyota",
#     "model": "Corolla S",
#     "year": 2025
# }
# mydict = thisdict.copy()
# print(mydict)
# print("")
# for x in mydict.values():
#     print(x)
# print("")
# for x, y in thisdict.items():
#     print(str(x) + " : " + str(y))
# print("")
# mydict1 = dict(thisdict)
# print("this" + str(mydict1))


# Nested dictionary
# myfamily = {
#     "first born": {
#         "name": "Emmanuel",
#         "year": 26
#     },
#     "Second born": {
#         "name": "Lordina",
#         "year": 20
#     },
#     "third born": {
#         "name": "Michelle",
#         "year": 18
#     }
# }
# print(myfamily)

# first_born = {
#     "name": "Emmanuel",
#     "year": 26
# }
# Second_born = {
#     "name": "Lordina",
#     "year": 20
# }
# third_born = {
#     "name": "Michelle",
#     "year": 18
# }
# myfamily1 = {  # embed different dictionary in one dictionary to make it a nested dictionary
#     "first born": first_born,
#     "second born": Second_born,
#     "third born": third_born
# }

# print("")
# print(myfamily1["first born"]["name"], myfamily1["first born"]["year"])
# print("")
# # Loop Through Nested Dictionaries
# for x, y in myfamily1.items():
#     print("")
#     print(x)

#     for z in y:
#         print(str(z) + " : ", str(y[z]))


# If / Else statement
# a = 33
# b = 33
# if a > b:
#     print("a is greater than b")
# elif a == b:
#     print("a and b are the same ")
# else:
#     print("everything is wrong")
# print(" ")

# # If / else boolean
# Is_Boolean = 0
# if Is_Boolean:
#     print("This statement is true")
# else:
#     print("It's a false statement")
# print("")

# # multiple elif statement
# score = 75

# if score >= 90:
#     print("Distinction")
# elif score >= 80:
#     print("Excellent")
# elif score >= 70:
#     print("Very Good")
# elif score >= 60:
#     print("Good")
# print("")

# a = 200
# b = 33
# # printing variables in a one line if/else
# bigger = a if a > b else b

# if a > b:
#     print(f"{a} is greater(>) {b}")

# # one line if/else statement
# print("A") if a < b else print("B")
# print("")
# print(f"Bigger is {bigger}")
# print(a if a > b else b)
# print(print(f"a = {a}") if a > b else print(f"b = {b}"))
# print(f"a = {a}" if a < b else f"b = {b}")

# Multiple Conditions on One Line
# a = 330
# b = 330
# print("A") if a > b else print(f"a = {a} == b = {b}") if a == b else print("B")

# print("")
# username = ""
# display_user = username if username else "Guest"
# print(f"Welcome, {display_user}")


# Logical if / else condition
# x = 30
# y = 70
# z = 80
# if x < y and y < z:
#     print(f"{x} is less than {y} and {y} is less than {z}")
# print("")
# if x > y or y < z:
#     print("at least one condition is true")

# if not x > y:
#     print(f"{x} is not greater than {y}")

# age = 25
# is_student = False
# has_discount_code = True

# if (age < 18 or age > 65) and not is_student or has_discount_code:
#     print("Discount applies")

# Pass statement
# a = 20
# b = 30
# if a > b:
#     pass
# else:
#     print("Access granted")


# def calculate_discount():
#     pass

# python match statement

# day = 3
# match day:
#     case 1:
#         print("Today's Monday")
#     case 2:
#         print("Today's wednesday")
#     case 4:
#         print("Today's Thursday")
#     case _:                         # underscore (_) is used for a default value
#         print("No day was found")

# fruits = input("type a fruit and hit enter\n")
# answer = "is the wrong answer"
# match fruits:
#     case "apple":
#         print(f"{fruits} {answer}")
#     case "Apple":
#         print(f"{fruits} is the right answer")
#     case _:
#         print(f"{fruits} is no where close to the answer")

# print("Type any number from 1 - 7 to know which date it is\n")
# days = int(input())
# match days:
#     case 1 | 2 | 3 | 4 | 5:
#         print("Today is a weekday")
#     case 6 | 7:
#         print("I love weekends!")
#     case _:
#         print("This number doesn't have a corresponding day")

# month = int(input())
# day = 4
# match day:
#     case 1 | 2 | 3 | 4 | 5 if month == 4:
#         print("A weekday in April")
#     case 1 | 2 | 3 | 4 | 5 if month == 5:
#         print("A weekday in May")
#     case _:
#         print("No match")

# While loop
# i = 0
# while i < 6:

#     print(i)
#     i += 1

# using break statement in while loop
# a = 0
# while a < 7:

#     if a == 3:
#         break
#     a += 1
#     print(a)

# adding else to a while loop
# b = 0
# while b < 9:
#     if not b == 3:
#         print(b)
#     b += 1
# else:
#     print("b is no longer 9")


# For loop
# for x in "banana":
#     print(x)

# for loop break statement
# fruits = ["apple", "banana", "mango"]
# for x in fruits:
#     # print(x)
#     if x == "banana":
#         continue
#     print(x)

# the range() function - adding an increment value by a third parameter
# for x in range(2, 50, 4):
#     print(x)
# else:
#     print("Finally finished")


# classes and objects
# class MyClass:
#     x = 5


# p1 = MyClass()
# print(f"this value is {p1.x}")

# deleting objects
# del p1
# print(p1)

# multiple objects
# p2 = MyClass()
# p3 = MyClass()
# print(p2.x)
# print(p3.x)

# adding the pass keyword to prevent an error
# class Person:
#     pass


# class Person:
#     def __init__(self, name, age):
#         self.nam = name
#         self.ag = age


# p1 = Person("Emil", 36)
# print(p1.nam)

# # Creating a class without the __init__() funtion


# class cars:
#     pass


# c1 = cars()
# c1.name = "Toyota"
# c1.year = 2024

# print(c1.name)


# class Students:
#     def __init__(self, fname, lname):
#         self.firstName = fname
#         self.lastName = lname

#     def studentName(self):
#         print(f"{self.firstName} {self.lastName}")

# if we initialize a constructor in a child/ derived class
# and still want to keep the inherited constructor (__ini__())
# This is the method below

# When you define __init__ in a child class, you are responsible for accepting
# ALL required parameters and passing them to the parent.


# class StudentClass(Students):
#     def __init__(self, fname, lname, year):
#         # Students.__init__(self, fname, lname)
#         # this will inherit all the methods in the parent class
#         super().__init__(fname, lname)
#         self.graduationYear = year

#     def welcome(self):
#         print(
#             f"Welcome {self.firstName} to the class of {self.graduationYear}")


# sc1 = StudentClass("Emmanuel", "Bill", 2024)
# sc1.studentName()
# print(sc1.graduationYear)
# sc1.welcome()

# students = {
#     1: {
#         "name": "Bill",
#         "age": 12,
#         "year": "year 5"
#     }
# }

# print(students[1]["age"])
