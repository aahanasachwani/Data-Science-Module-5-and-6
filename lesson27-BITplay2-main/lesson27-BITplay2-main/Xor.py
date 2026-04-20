def checkIfSame(num1 , num2):
    if ((num1 ^ num2) != 0):
        print("The both numbers are not same")
    else:
        print("Both numbers are same")

num1 = int(input("Enter first number : "))
num2 = int(input("Enyer your second number : "))

checkIfSame(num1 , num2)