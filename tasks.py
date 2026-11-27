#task 1
greetings = "Hello world!"
print(greetings)


#task 2

#name = input("Enter your name: ")
#age = int(input("Enter your age: "))
#print(name)
#print(age)
#print(f"Hello {name}, you are {age} years old!")


#task 3
number = 5
if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


#task 4 multiplication table 
#for numbers in range(1,13):
    #print(numbers * 7)

#task 5 factorial
number = int(input("Enter a number: "))
result = 1
for numbers in range (number, 0, -1):
    result = result * numbers
print(result)                                               