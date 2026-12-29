def binary_search(arr,target):
    low=0
    high=len(arr)-1

    while low <= high:
        mid=(low+high)//2

        if arr[mid]==target:
            return mid
        elif arr[mid] < target:
            low=mid+1
        else:
            high=mid-1
    return -1

arr=list(map(int,input("enter a array:").split()))
arr.sort()
print(arr)
target=int(input("enter a element to found:"))
result=binary_search(arr,target)

if result != -1:
    print("element found at index:",result)
else:
    print("element not found")

