# Book Recommendation System Using Machine Learning

## Overview

The Book Recommendation System is a Machine Learning project that recommends books to users based on book similarity and user ratings. The system analyzes rating patterns and uses cosine similarity to identify books that are similar to a selected book.

The project is deployed using Streamlit, providing an interactive web interface for users to receive book recommendations instantly.

---

## Features

- Recommend books based on similarity scores
- Machine Learning-based recommendation engine
- Cosine Similarity for finding related books
- User-friendly Streamlit web application
- Fast and efficient recommendation generation
- Data preprocessing and filtering for improved accuracy

---

## Technologies Used

### Programming Language
- Python

### Libraries
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle

---

## Dataset

The project uses the Book Recommendation Dataset containing:

- Books Information
- User Information
- User Ratings

Files used:
- Books.csv
- Users.csv
- Ratings.csv

---

## Project Workflow

### 1. Data Collection
Collected datasets containing book details, user information, and ratings.

### 2. Data Preprocessing
- Removed missing values
- Cleaned inconsistent records
- Prepared data for analysis

### 3. Data Filtering
- Filtered active users
- Filtered popular books based on rating counts

### 4. Pivot Table Creation
Created a user-book matrix where:
- Rows represent books
- Columns represent users
- Values represent ratings

### 5. Similarity Calculation
Applied Cosine Similarity on the pivot table to determine similarity between books.

### 6. Recommendation Generation
Generated recommendations by finding books with the highest similarity scores.

### 7. Deployment
Deployed the application using Streamlit.

---

## Machine Learning Technique

### Recommendation System

The project uses a Content-Based Collaborative Filtering approach.

### Cosine Similarity

Cosine Similarity measures the similarity between two book vectors.

Formula:

Cosine Similarity(A,B) = (A · B) / (||A|| × ||B||)

Books with higher similarity scores are recommended to users.


