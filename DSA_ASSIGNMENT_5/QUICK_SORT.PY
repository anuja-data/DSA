# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
A=list(map(int, input("Enter array elements: ").split()))
def quick_sort(A):
    if len(A)<=1:
        return A
    pivot=A[0]
    left=[]
    right=[]

    for i in A[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivot]+quick_sort(right)
print("ARRAY IS:",A)
print(quick_sort(A))
