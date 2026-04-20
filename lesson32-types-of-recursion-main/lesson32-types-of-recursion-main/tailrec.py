def tailrec(n , num):
    if n > num:
        return
    print(n)

    tailrec(n + 1, num)
n = int(input("Enter n to print : "))
tailrec(1, n)