# 1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]
B=[28, 17, 44, 5, 10, 81, 11]
def merge_sort(B):
    if len(B)<=1:
        return B
    mid=(len(B))//2
    left=merge_sort(B[:mid])
    right=merge_sort(B[mid:])
    result=[]

    while len(left) > 0 and len(right) > 0:
        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    result=result+left+right
    return result

print(merge_sort(B))
    