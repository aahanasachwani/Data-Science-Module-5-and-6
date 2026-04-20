def array_length(arr):

    if arr == []:
        return 0

    return 1 + array_length(arr[1:])

arr = list(map(int, input("Enter array elements separated by space: ").split()))

length = array_length(arr)

print("Length of the array:", length)