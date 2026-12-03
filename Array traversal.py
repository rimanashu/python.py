arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Array Elements:")

for i in range(n):
    print(arr[i])

print("Traversal Completed!")
