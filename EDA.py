#!/usr/bin/env python
# coding: utf-8

# 

# 

# 

# In[80]:


import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



def load_data():
    df = pd.read_csv("Zara_sales_EDA.csv", sep=";")

    df['name'] = df['name'].fillna("Unknown")
    df['description'] = df['description'].fillna("No description")

    df['Seasonal'] = df['Seasonal'].map({'Yes': 1, 'No': 0})

    return df


# In[81]:


df = pd.read_csv("Zara_sales_EDA.csv",sep=";")


# In[82]:


df.head()


# In[83]:


df.info()


# In[84]:


df.shape


# In[85]:


df.describe()


# In[86]:


df.isnull().sum()


# In[87]:


df['name'] = df['name'].fillna("Unknown")
df['description'] = df['description'].fillna("No description")


# In[88]:


df.isnull().sum()


# In[89]:


df.duplicated().sum()


# In[90]:


df.dtypes


# In[91]:


plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()


# In[92]:


df.dtypes


# In[93]:


# corr = df_encoded.corr()

# plt.figure(figsize=(18,12))
# sns.heatmap(corr, cmap='coolwarm')
# plt.show()


# In[94]:


for col in df.select_dtypes(include=['int64', 'float64']).columns:
    plt.figure(figsize=(8, 6))
    sns.histplot(df[col], bins=30, kde=True)
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()


# In[95]:


df['Seasonal'].unique()


# In[96]:


df['Seasonal'] = df['Seasonal'].map({'Yes': 1, 'No': 0})


# In[97]:


sales_per_seasonal = df.groupby('Seasonal')['Sales Volume'].sum()
print(sales_per_seasonal)


# In[98]:


avg_sales_per_seasonal = df.groupby('Seasonal')['Sales Volume'].mean()

print(avg_sales_per_seasonal)


# In[99]:


count_per_seasonal = df['Seasonal'].value_counts()

print(count_per_seasonal)


# In[100]:


sales_per_seasonal.plot(kind='bar')
plt.title("Total Sales by Seasonal Type")
plt.xticks([0,1], ['Non-Seasonal', 'Seasonal'], rotation=0)
plt.ylabel("Total Sales Volume")
plt.show()


# In[101]:


df['season'].unique()


# In[102]:


sales_per_season = df.groupby('season')['Sales Volume'].sum()
print(sales_per_season)

avg_sales_per_season = df.groupby('season')['Sales Volume'].mean()
print(avg_sales_per_season)

count_per_season= df['season'].value_counts()
print(count_per_season)


# In[108]:


sales_per_season.sort_values().plot(kind='bar')
plt.title("Total Sales by Season")
plt.ylabel("Sales Volume")
plt.xlabel("Season")
plt.xticks(rotation=0)
plt.show()


# In[109]:


df['section'].unique()


# In[110]:


sales_per_section = df.groupby('section')['Sales Volume'].sum()
print(sales_per_section)

avg_sales_per_section = df.groupby('section')['Sales Volume'].mean()
print(avg_sales_per_section)

count_per_section= df['section'].value_counts()
print(count_per_section)


# In[111]:


sales_per_section.sort_values().plot(kind='bar')
plt.title("Total Sales by Section")
plt.ylabel("Sales Volume")
plt.xlabel("Section")
plt.xticks(rotation=0)
plt.show()


# In[112]:


df['Product Position'].unique()


# In[113]:


sales_per_pp= df.groupby('Product Position')['Sales Volume'].sum()
print(sales_per_pp)

avg_sales_per_pp = df.groupby('Product Position')['Sales Volume'].mean()
print(avg_sales_per_pp)

count_per_pp= df['Product Position'].value_counts()
print(count_per_pp)


# In[114]:


sales_per_pp.sort_values().plot(kind='bar')
plt.title("Total Sales by Product Position")
plt.ylabel("Sales Volume")
plt.xlabel("Product Position")
plt.xticks(rotation=0)
plt.show()


# In[115]:


df['Product Category'].unique()


# In[116]:


df['brand'].unique()


# In[117]:


df['material'].unique()


# In[118]:


sales_per_material = df.groupby('material')['Sales Volume'].sum()
print(sales_per_material)

avg_sales_per_material = df.groupby('material')['Sales Volume'].mean()
print(avg_sales_per_material)

count_per_material= df['material'].value_counts()
print(count_per_material)


# In[119]:


sales_per_material.sort_values().plot(kind='bar')
plt.title("Total Sales by Material")
plt.ylabel("Sales Volume")
plt.xlabel("Material")
plt.xticks(rotation=0)
plt.show()


# In[120]:


df['origin'].unique()


# In[121]:


sales_per_origin = df.groupby('origin')['Sales Volume'].sum()
print(sales_per_origin)

avg_sales_per_origin = df.groupby('origin')['Sales Volume'].mean()
print(avg_sales_per_origin)

count_per_origin= df['origin'].value_counts()
print(count_per_origin)


# In[122]:


sales_per_origin.sort_values().plot(kind='bar')
plt.title("Total Sales by Origin")
plt.ylabel("Sales Volume")
plt.xlabel("Origin")
plt.xticks(rotation=0)
plt.show()


# In[ ]:




