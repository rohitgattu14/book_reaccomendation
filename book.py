#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd


# In[6]:


import os

os.getcwd()


# In[9]:


import xlrd


# In[2]:


import pandas as pd
books = pd.read_csv(r"C:\Users\USER\books.xls")


# In[3]:


books.head()


# In[4]:


books.columns


# In[12]:


books.isnull().sum()


# In[13]:


books['authors'] = books['authors'].fillna('')


# In[14]:


books = books[['title','authors']]


# In[15]:


books.columns


# In[16]:


books.isnull().sum()


# In[17]:


books['authors'] = books['authors'].astype(str)


# In[18]:


books['features'] = (
    books['authors'] + " " +
    books['title']
)


# In[19]:


books['features'] = books['features'].fillna('')


# In[20]:


from sklearn.feature_extraction.text import CountVectorizer


# In[21]:


cv = CountVectorizer()


# In[22]:


matrix = cv.fit_transform(books['features'])


# In[23]:


from sklearn.metrics.pairwise import cosine_similarity


# In[24]:


similarity = cosine_similarity(matrix)


# In[32]:


import streamlit as st


# In[33]:


def recommend(book_name):

    if book_name not in books['title'].values:

        return ["Book not found"]

    index = books[books['title'] == book_name].index[0]

    distances = list(enumerate(similarity[index]))

    books_list = sorted(
        distances,
        key=lambda x:x[1],
        reverse=True
    )[1:6]

    recommended_books = []

    for i in books_list:

        recommended_books.append(
            books.iloc[i[0]]['title']
        )

    return recommended_books


# Streamlit UI
st.title("Book Recommendation System")


selected_book = st.selectbox(
    "Select a Book",
    books['title'].values
)


if st.button("Recommend"):

    recommendations = recommend(selected_book)

    st.subheader("Recommended Books")

    for book in recommendations:

        st.write(book)


# In[ ]:




