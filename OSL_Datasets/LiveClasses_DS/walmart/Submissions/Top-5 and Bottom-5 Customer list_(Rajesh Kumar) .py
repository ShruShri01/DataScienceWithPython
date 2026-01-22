#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import numpy as np
df1=pd.read_excel('C:\\Users\\Dell\\OneDrive\\Desktop\\PythonWithData Science\\Sample - Superstore.xls')


# In[4]:


rm=df1.groupby('Customer Name')['Sales'].sum()

rm = rm.reset_index().sort_values(by=['Sales'], ascending=[False])

print(rm)


# In[5]:


List1=rm.head(5)

List2=rm.tail(5)
df=[List1,List2]
result = pd.concat(df, axis=1) 
result


# In[ ]:




