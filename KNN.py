import numpy as np
import matplotlib.pyplot as plt
import seaborn 
seaborn.set()
X=np.random.rand(10,2)
plt.scatter(X[:, 0],X[:, 1], s=20)
dist_sq =np.sum((X[:, np.newaxis, :] - X[np.newaxis, :, :])** 2, axis=-1)
k=2
nearest_partition=np.argpartition(dist_sq,k+1,axis =1)
print(nearest_partition)
plt.scatter(X[:,0],X[:,1], s=100)
k=2
for i in range(X.shape[0]):
    for j in nearest_partition[i, :k+1]:
        plt.plot(*zip(X[j], X[i]), color='black')
        

