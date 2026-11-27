def fizzbuzz_plus(n):
    for n in range(1,n):
        if n % 3 and n % 5 and n % 7 == 0:
            return "FizzBuzzBazz"
        elif n % 3 == 0:
            return "Fizz"
        elif n % 5 == 0:
            return "Buzz"
        elif n % 7 == 0:
            return "Bazz"
        # else:
        #     return 0
print(fizzbuzz_plus(105))
print(fizzbuzz_plus(3))
print(fizzbuzz_plus(21))
print(fizzbuzz_plus(35))
print(fizzbuzz_plus(0))





# def fizzbuzz_plus(n):
#     res = []
#     word = ""
#     for n in range(1,n, limit = 105 ):
#         if n % 15 == 0:
#             word += "Fizz"
#         elif n % 3 == 0:
#             word += "Buzz"
#         elif n % 7 == 0:
#             word += "Bazz"
#         elif n %
        
print(fizzbuzz_plus(15))
print(fizzbuzz_plus(15))







def fizzBuzz_plus(n):
    res = []
    for i in range(1, n + 1):
        word = (
            ("fizz" if i % 3 == 0 else "")
            + ("buzz" if i % 5 == 0 else "")
            + ("bazz" if i % 7 == 0 else "")
        )
        if word:
            res.append(word)
        else:
            res.append(str(i))
    return res

print(fizzBuzz_plus(15))
print(fizzBuzz_plus(21))
print(fizzBuzz_plus(105))
print(fizzBuzz_plus(4))




        




        