# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 4
# Question Number: 4.3

import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
rng=np.random.default_rng(42)
a=rng.integers(10,100,120).astype(float);m=a.reshape(30,4);weekly=m.reshape(3,10,4)
np.savetxt(p/'sales_matrix.csv',m,delimiter=',',header='Store1,Store2,Store3,Store4',comments='')
for axis in (0,1):
    for fn in (np.sum,np.mean,np.std,np.argmax):print(axis,fn.__name__,fn(m,axis=axis))
print('First period, first store:',weekly[0,:,0]);print('Outliers:',m[m>np.percentile(m,90)])
print('Tax adjusted:',m*1.05);print('Daily shares:',m/m.sum(axis=1,keepdims=True)*100)
m[0,0]=-1;masked=np.ma.masked_less(m,0);med=np.ma.median(masked,axis=0);clean=np.where(m<0,med,m)
print('Cleaned:',clean)
