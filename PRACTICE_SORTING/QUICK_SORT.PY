M=[59,32,22,19,494]
def quick_sort(M):
    if len(M)<=1:
        return M
    pivot=M[0]
    left=[]
    right=[]

    for i in M[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivot]+quick_sort(right)

print(quick_sort(M))