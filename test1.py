import numpy as np
'''name=['amisha','chandana','bhavya','indira']
age=[20,22,21,23]
weight=[55.0,49.5,60.2,45.0]
x=np.zeros(4,dtype=int)
print(x)
data =np.zeros(4,dtype={'names':('name','age','weight'),
                        'formats':('U10','i4','f8')})
print(data.dtype)
data['name']=name
data['age']=age
data['weight']=weight
print(data)
print(data[0])
print(data['name'])
print(data[-1]['age'])
print(data[data['age']<21]['name'])
print(np.dtype('U10','i4','f8'))'''


tp = np.dtype([('id','i8'),('mat','f8',(3,3))])
print(tp)
X=np.zeros(2,dtype=tp)
print(X['mat'][0])
print(X['id'][0])
