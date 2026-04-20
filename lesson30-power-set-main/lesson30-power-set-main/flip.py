def totalFlips(n , m):

    flips = 0

    while(n > 0 or m > 0):
        t1 = (n & 1)
        t2 = (m & 2)
        if(t1 != t2):
            flips += 1
        n >>= 1
        m >>= 1 

    return flips

n = int(input("Enter First number : "))
m = int(input("Enter Second number"))

print("\nNumber of flips needed : ",totalFlips(n,m))