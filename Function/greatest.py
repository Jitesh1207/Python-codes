def greatestvalue(num):
    print(f"The greatest number is: {num}")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
num4 = int(input("Enter fourth number: "))

greatest = num1
if (num2 > greatest and num2 > num3 and num2 > num4):
    greatest = num2
elif (num3 > greatest and num3 > num4):
    greatest = num3
elif (num4 > greatest):
    greatest = num4

greatestvalue(greatest)