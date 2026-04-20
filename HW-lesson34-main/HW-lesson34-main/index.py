def is_power_of_two(n):

    if n == 1:
        return True
    if n <= 0 or n % 2 != 0:
        return False

    return is_power_of_two(n // 2)

num = int(input("Enter your number: "))

if is_power_of_two(num):
    print("Yes, it is a power of 2")
else:
    print("No, it is not a power of 2")