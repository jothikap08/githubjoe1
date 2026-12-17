LIST []

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", fruits)

print("First Fruit:", fruits[0])

fruits.append("Grapes")
print("After Adding:", fruits)

fruits.remove("Banana")
print("After Removing:", fruits)

fruits[1] = "Pineapple"
print("After Updating:", fruits)

print("Length:", len(fruits))


TUPLE ()

numbers = (10, 20, 30, 40, 50)

print("Original Tuple:", numbers)

print("First Element:", numbers[0])

print("Length:", len(numbers))

print("Count:", numbers.count(20))

print("Index:", numbers.index(30))

for num in numbers:
    print(num)


SET {}

numbers = {10, 20, 30, 40, 20}

print("Original Set:", numbers)

numbers.add(50)
print("After Adding:", numbers)

numbers.remove(20)
print("After Removing:", numbers)

print("Length:", len(numbers))

print("Is 30 present?", 30 in numbers)

for num in numbers:
    print(num)


DICTIONARY {}


student = {
    "name": "Jothika",
    "age": 21,
    "department": "CSE",
    "college": "Paavai"
}

print("Original Dictionary:", student)

print("Name:", student["name"])

student["year"] = "Final Year"
print("After Adding:", student)

student["age"] = 22
print("After Updating:", student)

student.pop("college")
print("After Removing:", student)

for key, value in student.items():
    print(key, ":", value)

