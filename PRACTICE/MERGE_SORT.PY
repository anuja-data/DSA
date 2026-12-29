a=[7347,23,2846,2]
def merge_sort(a):
    if len(a)<=1:
        return a

    mid=len(a)//2
    left=merge_sort(a[:mid])
    right=merge_sort(a[mid:])
    result=[]

    while len(left)>0 and len(right)>0:
        if left[0]<right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    result=result+left+right
    return result
print(merge_sort(a))