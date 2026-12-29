M=[835,289,10,2]
for i in range(len(M)):
    for j in range(i+1,len(M)):
        if M[i]>M[j]:
            M[i],M[j]=M[j],M[i]
print(M)