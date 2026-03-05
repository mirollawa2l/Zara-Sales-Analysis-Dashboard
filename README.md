# Zara Sales Analysis Dashboard

## Overview

This project analyzes **Zara product sales data** and presents insights using **Exploratory Data Analysis (EDA)** and an **interactive Streamlit dashboard**.

The goal of the project is to understand patterns in Zara product sales based on factors such as:

- Season
- Seasonal vs Non-Seasonal products
- Product section
- Material
- Product origin
- Pricing and sales volume

The project includes:

- Data cleaning and preprocessing
- Exploratory Data Analysis
- Data visualization
- An interactive dashboard with authentication

---

# Dataset

The dataset used is:

`Zara_sales_EDA.csv`

It contains information about Zara products including:

| Column       | Description                  |
| ------------ | ---------------------------- |
| name         | Product name                 |
| description  | Product description          |
| price        | Product price                |
| Sales Volume | Number of units sold         |
| Seasonal     | Whether the item is seasonal |
| season       | Season of the product        |
| section      | Product section              |
| material     | Product material             |
| origin       | Manufacturing origin         |

---

# Project Structure

```
project/
│
├── Zara_sales_EDA.csv
├── EDA.ipynb
├── EDA.py
├── dashboard.py
└── README.md
```

| File               | Description                                           |
| ------------------ | ----------------------------------------------------- |
| EDA.ipynb          | Notebook containing the exploratory data analysis     |
| EDA.py             | Python module used to load and preprocess the dataset |
| dashboard.py       | Streamlit interactive dashboard                       |
| Zara_sales_EDA.csv | Dataset                                               |

---

# Exploratory Data Analysis (EDA)

The analysis includes:

### Data Understanding

- Dataset structure
- Data types
- Summary statistics

### Data Cleaning

- Handling missing values
- Removing duplicates
- Encoding categorical variables

### Visual Analysis

The following visualizations were created:

- Correlation heatmap
- Distribution of numeric variables
- Sales by Seasonal products
- Sales by Season
- Sales by Section
- Sales by Material
- Sales by Origin

These visualizations help identify factors affecting product sales.

---

# Streamlit Dashboard

The project includes an **interactive dashboard built with Streamlit**.

### Features

- User **Login & Signup system**
- Dataset overview metrics
- Data preview
- Correlation heatmap
- Interactive distribution plots
- Multiple sales analysis visualizations

### Dashboard Pages

1. Dataset Overview
2. Data Sample
3. Correlation Heatmap
4. Numeric Distributions
5. Sales Analysis

---

# Authentication System

The dashboard includes a simple authentication system using **hashed passwords**.

Default login:

```
Username: admin
Password: 1234
```

Passwords are stored using **SHA256 hashing**.

---

# Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn streamlit
```

---

# Running the Dashboard

Run the Streamlit dashboard using:

```bash
streamlit run dashboard.py
```

The application will open automatically in your browser.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

---

# Key Insights

Some of the insights obtained from the analysis include:

- Seasonal products show different sales patterns compared to non-seasonal items.
- Sales vary significantly across different product sections.
- Material type influences product sales.
- Certain seasons generate higher sales volume.

---

# Future Improvements

Possible improvements for the project:

- Add more interactive filters in the dashboard
- Include price vs sales analysis
- Implement machine learning models to predict sales
- Deploy the dashboard online
