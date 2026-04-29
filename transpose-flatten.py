import numpy
n,m = map(int,input().split())
arr = []
for i in range(n):
    row = list(map(int,input().split()))
    arr.append(row)

arr1 = numpy.array(arr)
print(arr1.transpose())
print(arr1.flatten())

