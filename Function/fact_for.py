def fact(num):
    print(f"Factorial of {number} is: {num} ")

number = int(input("Enter a number for factorial: "))
factorial = 1
if number < 0:
    print("Sorry! you enter wronge input")
else:
    for i in range(1, number+1, 1):
        factorial *= i

fact(factorial)