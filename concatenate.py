import numpy

n,m,p = map(int,input().split())
arr1 = []
arr2 = []

for i in range(n):
    arr1.append(list(map(int,input().split())))
    
for j in range(m):
    arr2.append(list(map(int,input().split())))
    
arr1 = numpy.array(arr1)
arr2 = numpy.array(arr2)

print(numpy.concatenate((arr1,arr2),axis = 0))

