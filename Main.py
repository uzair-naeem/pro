# 1. print
print("Hello Python")

# 2. Variables for Strings
name = "Uzair"
print(name)

# 3. Variables for Numbers
age = 20
print(age)

# 4. Math expressions: Familiar operators
a = 10
b = 3
print(a + b, a - b, a * b, a / b)

# 5. Variable Names Legal and Illegal
legal_name = "OK"
_age = 21
# 2name = "Wrong"  # Illegal (number se start nahi hota)

# 6. Math expressions: Unfamiliar operators
print(a % b)   # remainder
print(a ** b)  # power

# 7. Math expressions: Eliminating ambiguity
result = (2 + 3) * 4
print(result)

# 8. Concatenating text strings
first = "Hello"
second = "World"
print(first + " " + second)

# 9. if statements
num = 10
if num > 5:
    print("Number is greater than 5")

# 10. Comparison operators
print(5 == 5)
print(5 != 3)
print(5 > 2)

# 11. else and elif statements
marks = 75
if marks >= 80:
    print("A grade")
elif marks >= 60:
    print("B grade")
elif marks >= 50:
     print("C grade")
else:
    print("Fail")

# 12. Testing sets of conditions
age = 20
if age > 18 and age < 30:
    print("Young adult")

# 13. if statements nested
num = 10
if num > 0:
    if num % 2 == 0:
        print("Positive even number")

# 14. Comments
# This is a single line comment by using (#)

# 15. Lists
fruits = ["apple", "banana", "orange"]
print(fruits)

# 16. Lists: Adding and changing elements
fruits.append("mango")
fruits[0] = "grapes"
print(fruits)

# 17. Lists: Taking slices out of them
print(fruits[1:3])

# 18. Lists: Deleting and removing elements
del fruits[0]
fruits.remove("banana")
print(fruits)

# 19. Lists: popping elements
item = fruits.pop()
print(item)
print(fruits)

# 20. Tuples
colors = ("red", "green", "blue")
print(colors)
