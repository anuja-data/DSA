# A=[72347,28,2,192]
A=list(map(int,input("enter a numbers:").split()))
print(A)
for i in range(len(A)):
    for j in range(len(A)-1):
        if A[j]>A[j+1]:
            A[j],A[j+1]=A[j+1],A[j]
print(A)