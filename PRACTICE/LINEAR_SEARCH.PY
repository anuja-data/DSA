def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr=[677,28,12,3444,-1]
target=int(input("enter a element to find:"))
result=linear_search(arr,target)

if result != -1:
    print("element found at index:",result)
else:
    print("element not found")