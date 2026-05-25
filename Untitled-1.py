print ("Shatakshi")
print("My name is Shatakshi")
print("My age is 23")
print("My city is Nanded")
print("Welcome to Python Learning")

name = "Shatakshi"
print(name)

age = 23
college = "MGM's college of Engineering"
city = "Nanded"
print(age, college, city)

a = 10
b = 20
print (a + b)

salary = 5000
print (salary + 5000)

name = input("What is your name?")
print("Hello", name)

city = input("In which city do you live in?")
print("I live in", city)

a = int(input("Enter your number:"))
b = int(input("Enter your number:"))
print (a + b)

name = input("What is your name?")
age = int(input("What is your age?"))
print ("My name is", name , "and my age is", age)

name = input("What is your name?")
course = input("What is the name of your course?")
age = input("What is your age?")
print("My name is", name, "and my course is", course, ".", "My age is", age)

numbers = [11, 12, 13, 14, 15]
#print(numbers[0])
print(numbers[-1])

colors = ["Red", "Blue", "Green"]
colors[1] = "Yellow"
print(colors)

cities = ["Pune", "Mumbai"]
cities.append("Delhi")
print(cities)

numbers = [1, 2]
numbers.append(3)
numbers.append(4)
print(numbers)

colours = ["Red", "Blue", "Green"]
#colours.remove("Blue")
#print(colours)
print(colours.index("Green"))


cities = ["Pune", "Mumabi", "Delhi", "Chennai"]
print(len(cities))

#Loops : loops means repeating something multiple times
for i in range(3):
    print("Python")

for i in range (1, 5):
    print(i)

for i in range (2, 9):
    print(i)

for i in range (2, 12, 2):
    print(i)


numbers = [10, 25, 8, 40, 15]
for num in numbers:
      if num > 20:
         print (num)


numbers = [3, 6, 9, 12, 15]
for num in numbers:
     if num % 3 == 0:
        print (num)


numbers = [2, 5, 8, 11, 14]
for num in numbers:
     if num % 2 == 0:
        print (num)


numbers = [1, 2, 3, 4, 5, 6]
for num in numbers:
      if num % 2 !=  0:
          print (num)


numbers = [10, 25, 30, 45, 50]
for num in numbers:
      if num % 5 == 0 and num % 10 == 0:
         print (num)