import numpy as np
np.random.seed(0)
'''x3= np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
print(x3.reshape((3, 4)))  # valid, because 3 * 4 = 12

print(x3[np.newaxis,:2])


print(x1)
x1_sub = x1[:4]
x1_sub[0]=50
print(x1)
print(x1.shape)
x4=x3.reshape(4,3)
print(x4)
x5=x3.reshape(2,3,2)
print(x5)

x=np.array([1,2,3])
y=np.array([4,5,6])
print(np.concatenate([x,y]))
d2 = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 2)  # shape becomes (6, 1)

# Now you can concatenate along axis=1
result = np.concatenate([d2, d2], axis=1)
print(result)
print(np.vstack([x,d2]))

x1=np.array([1,2,3])
d2=np.random.randint(10,size=(3,4))
#print(np.vstack([x1,d2]))
print(np.hstack([d2,x1.reshape(-1,1)]))

arr=np.array([1,2,3,4,5,6,7,8])
a,b,c =np.split(arr,[3,5])
print(a)
print(b)
print(c)
array1=np.arange(16).reshape((4,4))
print(array1)
a1,a2=np.vsplit(array1,[2])
b1,b2=np.hsplit(array1,[2])
print(a1)
print(a2)
print(b1)
print(b2)
x = np.array([3,5,1,7,6])

i=np.sort(x)
x.sort()
print(x)
print(i)
y = np.array([2,1,4,3,5])
j=np.argsort(y)
print(j)
rand=np.random.RandomState(42)
X=rand.randint(0,10,(3,4))
print(X)
i=np.sort(X,axis=1)
j=np.sort(X,axis=0)
print(j)
print(i)
arr = np.array([7,2,3,1,6,5,4])
i=np.partition(arr,4)
print(i)
rand=np.random.RandomState(42)

X=rand.randint(0,10,(3,4))
print(X)
j=np.argpartition(X,axis=1)
print(j)'''