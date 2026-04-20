def first_set_bit(n):
    if n == 0:
        return 0   
    
    position = 1
    
    while n > 0:
        if n & 1:        
            return position
        n = n >> 1      
        position += 1

num = int(input("Enter number: "))

result = first_set_bit(num)

if result == 0:
    print("No set bit found")
else:
    print("Position of the first set bit:", result)