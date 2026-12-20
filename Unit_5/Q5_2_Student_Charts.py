# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 5
# Question Number: 5.2

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
rng=np.random.default_rng(42);subjects=['Python','Math','English','DBMS','Networks']
df=pd.DataFrame(rng.integers(35,101,(25,5)),columns=subjects);df.insert(0,'Name',[f'Student {i+1}' for i in range(25)])
df['Total']=df[subjects].sum(axis=1);df['Percentage']=df.Total/5
df['Grade']=pd.cut(df.Percentage,[-1,40,60,75,90,101],labels=['F','D','C','B','A'],right=False)
df.to_csv(p/'students.csv',index=False);print(df);print(df[subjects].mean())
fig,ax=plt.subplots();bars=ax.bar(subjects,df[subjects].mean(),color=['#4477aa','#66ccee','#228833','#ccbb44','#aa3377'],label='Average marks');ax.bar_label(bars,fmt='%.1f');ax.set(title='Subject averages',ylabel='Marks',ylim=(0,100));ax.grid(axis='y',alpha=.3);ax.legend();fig.tight_layout();fig.savefig(p/'bar_chart.png',dpi=300);plt.close(fig)
counts=df.Grade.value_counts();counts=counts[counts>0];fig,ax=plt.subplots();ax.pie(counts,labels=counts.index,autopct='%1.1f%%',explode=[.1]+[0]*(len(counts)-1));ax.set_title('Grade distribution');ax.legend(title='Grades');fig.tight_layout();fig.savefig(p/'pie_chart.png',dpi=300);plt.close(fig)
fig,ax=plt.subplots();ax.hist(df.Percentage,bins=8,edgecolor='black',label='Students');ax.set(title='Overall percentage distribution',xlabel='Percentage',ylabel='Frequency');ax.grid(axis='y',alpha=.3);ax.legend();fig.tight_layout();fig.savefig(p/'histogram.png',dpi=300);plt.close(fig)
