def fact(num):
    print(f"Factorial of {number} is: {num}")

number = int(input("Enter a number for factorial: "))
factorial = 1

while number >= 1:
    factorial *= number
    number -= 1
fact(factorial)