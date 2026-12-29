A=[347,98,13333,455]
def quick_sort(A):
    if len(A)<=1:
        return A
    pivot=A[0]
    left=[]
    right=[]

    for i in A [1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivot]+quick_sort(right)

print(quick_sort(A))