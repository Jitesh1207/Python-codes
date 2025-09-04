def isprime(num):
    if (num <= 1):
        return False
    elif (num==2):
        return True
    else:
        for i in range (2, num):
            if (num%i == 0):
                return False
            else:
                return True
            
number = int(input("Enter a number: "))
if isprime(number):
    print(f"{number} is prime number")
else:
    print(f"{number} is not a prime number")