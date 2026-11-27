#new_patient = "John Smith"
#age = 20
#print(new_patient)

#age = 56.9
#print(20 + (age))

#birth_year = 2002
#age =  2026 - (birth_year)
#print(age)


#course = "python for beginners" 
#print(course.upper())
#print(course.find ("y"))
#print(course.replace("for " , "4 " ))
#print('python' in course)
#print("faith" in course )

#x = 10
#print(x ** 3)
#print(x)
#price = 27
#print(price > 10 and price < 30)

temperature = float(input("Enter a number: "))
if temperature > 25:
    print("It's a hot day")
elif temperature > 20:
    print("It's a good day")
elif temperature > 10:
    print("It's a great day")
else:
    print("It's cold")

weight = 170
if weight > 70:
    print("kg")


i = 1
while i <= 5:
    if i == 3:
      i += 1
      break
    print(i)
    i = (i + 1)


names = ["Idowu", "Faith", "Lara", "Gbemi"]
names[0] = "Id"
print(names)
print(names[0])
print(names[-1])

numbers = [1, 2 , 3, 4, 5]
for items in numbers:
    print(items)






    numbers = range(5)
    for numbers in numbers:
        print(numbers)
numbers = (1, 2, 3)
print(numbers)



#Oop 
class Wallet:
    def __init__(self,balance):
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
           self._balance += amount

    def withdraw(self,amount):
        

    
    

