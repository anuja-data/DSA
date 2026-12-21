Y=[37,20,40,38,29]
def merge_sort(Y):
    if len(Y)<=1:
        return Y

    mid=len(Y)//2
    left=merge_sort(Y[:mid])
    right=merge_sort(Y[mid:])
    result=[]

    while len(left)>0 and len(right)>0:
        if left[0]<right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    result=result+left+right
    return result
print(merge_sort(Y))