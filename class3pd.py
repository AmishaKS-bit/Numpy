import pandas as pd
import numpy as np

'''df =pd.read_csv('sample_employees.csv')
print(df)
df =pd.DataFrame(np.arange(0,15).reshape(3,5),index=['R0','R1','R2'],columns=['C0','C1','C2','C3','C4'])
print(df)
print(df['C1'].unique)
print(df['C1'].value_counts())
print(df[df['C2']>7])'''
from io import StringIO, BytesIO
'''data =('col1,col2,col3\n'
       'x,y,1\n'
       'a,b,2\n'
       'c,d,3')
print(type(data))
print(StringIO())
print(pd.read_csv(StringIO(data)))
df=pd.read_csv(StringIO(data), usecols=['col1','col3'])
print(df)
print(df.to_csv('class3pd.csv'))
data =('a,b,c,d\n'
        '1,2,3,4\n'
        '5,6,7,8\n'
        '9,10,11,12')
print(data)
#df =pd.read_csv(StringIO(data), dtype=float)
df=pd.read_csv(StringIO(data),dtype={'b':int,'c':float,'a':'int64','d':str})
print(df)
print(df['c'][1])
print(df.dtypes)
data =('index,a,b,c,\n'
        '4,apple,bat,5.7\n'
        '8,orange,cow,10\n')
print(data)
df=pd.read_csv(StringIO(data),index_col=0)
print(df)
data =('a,b,c\n'
        '4,apple,bat\n'
        '8,orange,cow')
df=pd.read_csv(StringIO(data), usecols=['a','c'],index_col=0)
print(df)'''
data ='a,b\n"hello, ;"Amisha;",nice to meet u",5'
pf=pd.read_csv(StringIO(data), escapechar=';')
print(pf)

               