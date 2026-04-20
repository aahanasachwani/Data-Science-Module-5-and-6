def swap1(a , b):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print("swapping: a = ",a,"b = ",b)

def swap2(a , b):
    a = ( a & b) + (a | b)
    b = a + (~b) + 1
    a = a + (~b) + 1
    print("swapping : a = ",a,"b = ",b)

swap1(10,15)
swap2(10,15)