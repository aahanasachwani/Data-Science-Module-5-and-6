def evenodd (n):
    if(n ^ 1 == n + 1):
        print("The the number is even number")
    else:
        print("The number is odd number")

num = int(input("Enter your number = "))

evenodd(num)