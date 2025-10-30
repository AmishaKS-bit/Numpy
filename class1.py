import numpy as np
np.random.seed(0)
'''my_list=[1,2,3,4,5]
arr=np.array(my_list)
print(type(arr))
print(arr)
print(arr.shape)
#print(arr.reshape)
my_list1=[2,3,4,5,6]
my_list2=[6,7,8,9,0]
my_list3=[10,11,12,13,14]
arr1=np.array([my_list1,my_list2,my_list3])
print(arr1)
print(arr1.shape)
print(arr1.reshape(5,3))
print(arr1.reshape(1,15))
print(arr1.reshape(15,1))'''

# Indexing
arr3=np.array([1,2,3,4,5,6,7,8,9,2,4,6,8,1,9])
#print(arr3.shape)
arr=arr3.reshape(3,5)
print(arr)
print(arr[1:,3:])
print(arr[0:2,2:4])
print(arr[1:2,1:4])
arr1=np.arange(0,10,step=2)
print(arr1)
arr2=np.linspace(1,10,50)
print(arr2)
arr[2:,:]=20
print(arr)
arr4=arr.copy()
print(arr)
arr4[2:,:]=30
print(arr3)
val=3
print(arr3<9)
print(arr/2)
print(arr[arr>19])
arr6=np.ones([2,5],dtype=int)
print(arr6)
arr8=np.random.randint(3,10,size=(3,3))
print(arr8)
arr9=np.random.rand(3,3)
print(arr9)
arr0=np.random.randn(3,3)
print(arr0)
ar=np.random.randint(0,101,10).reshape(2,5)
print(ar)
a=np.random.random_sample([1,5])
print(a)








