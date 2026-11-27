def greeting():
    print("Welcome Larah")
    print("Have a nice day today!")

my_str = "Hello World"
print(len(my_str)) 
print(my_str[5])  

def multiply(*numbers):
    total = 1
    for numbers in numbers:
        total*= numbers
    return total
print(multiply (8, 5, 3,8))
    
