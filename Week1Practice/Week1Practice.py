print("hi")
print("Hello World")
name=input("What is your name?:")
print("Hello " + name)
age= int(input("What is your age?:"))
if age >=18:
    print("You are an adult")
else:
    print("you are not legally an adult")

number = int(input("Enter a number:"))
if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
      print("First is bigger")
elif a<b: 
      print("Second is bigger")
else:
      print("Both numbers are equal")