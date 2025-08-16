#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np

def compute_residual_energy(df, battery_capacity_kj=10.2, time_elapsed=500):
  
    # Randomize energy consumption rate between 0.001 and 0.01 kJ/s (1–10 mJ/s)
    np.random.seed(42) 
    df['energy_consumption_rate_kj'] = np.random.uniform(0.001, 0.01, size=len(df))

    df['residual_energy_kj'] = battery_capacity_kj - df['energy_consumption_rate_kj'] * time_elapsed
    df['residual_energy_kj'] = df['residual_energy_kj'].clip(lower=0)

    return df[['Node_ID', 'energy_consumption_rate_kj', 'residual_energy_kj']]


# In[6]:


df = pd.read_csv(r"D:\simulation world\10 deployments of 100 sensors\sensor_nodes.csv")
result = compute_residual_energy(df, battery_capacity_kj=10.2, time_elapsed=500)
print(result.head(50))


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




