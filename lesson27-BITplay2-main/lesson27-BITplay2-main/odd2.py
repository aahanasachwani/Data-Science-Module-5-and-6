def printTwoOdd(arr , size):
    xorof2 = arr[0]
    x = 0
    y = 0

    for i in range(1 , size):
        xorof2 = xorof2 ^ arr[i]

    setbit = xorof2 & ~(xorof2 - 1)

    for i in range(size):
        if(arr[i] & setbit):
            x = x ^ arr[i]
        else:
            y = y ^ arr[i]
    print("The two odd occurring numbers are : ",x ,"&",y)

arr = []

n = int(input("Enter array size : "))
m = n
while(n):
    num = int(input("Enter number : "))
    arr.append(num)
    n-=1
printTwoOdd(arr , m)