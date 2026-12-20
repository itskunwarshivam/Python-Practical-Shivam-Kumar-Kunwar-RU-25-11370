# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
rows=[[i+1,f'2026-01-{i+1:02}', ['North','South','East'][i%3],['Tech','Food'][i%2],['Laptop','Snack'][i%2],i+2,100+i*10] for i in range(15)]
df=pd.DataFrame(rows,columns=['Order_ID','Date','Region','Category','Product','Units_Sold','Unit_Price'])
df.loc[2,'Units_Sold']=np.nan;df.loc[4,'Region']=None;df.loc[6,'Unit_Price']=np.nan
df=pd.concat([df,df.iloc[:2]],ignore_index=True);df.to_csv(p/'sales.csv',index=False)
df=df.drop_duplicates().copy()
for c in ['Units_Sold','Unit_Price']:df[c]=df[c].fillna(df[c].median())
for c in ['Region','Category','Product']:df[c]=df[c].fillna(df[c].mode()[0])
df['Total_Sales']=df['Units_Sold']*df['Unit_Price']
print(df.loc[df.Total_Sales>500]);print(df.iloc[:5]);print(df.describe())
for c in ['Region','Category']:print(df.groupby(c)['Total_Sales'].agg(['sum','mean','count']))
df.to_csv(p/'cleaned_sales.csv',index=False)
