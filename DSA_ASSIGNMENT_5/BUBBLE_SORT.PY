# 3. Write a program to accept array elements from user and perform following operations 
# a. Create Bubble_Sort Function to sort given array 

A=list(map(int, input("Enter array elements: ").split()))
for i in range (len(A)):
    for j in range(len(A)-1):
        if A[j]>A[j+1]:
            A[j],A[j+1]=A[j+1],A[j]
print(A)
