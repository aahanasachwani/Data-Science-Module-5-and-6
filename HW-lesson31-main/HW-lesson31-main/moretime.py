import time

def fibonacci_fast(n):
    a = 0
    b = 1

    for i in range(n):
        a, b = b, a + b

    return a

n = int(input("Enter number: "))

start = time.time()

result = fibonacci_fast(n)

end = time.time()

print("Fibonacci =", result)
print("Time taken =", end-start)