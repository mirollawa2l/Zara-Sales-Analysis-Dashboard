import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from EDA import load_data
import hashlib

st.set_page_config(page_title="Zara Sales Dashboard", layout="wide")


if "users" not in st.session_state:
    st.session_state["users"] = {"admin": hashlib.sha256("1234".encode()).hexdigest()}
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def signup_user(username, password):
    if username in st.session_state["users"]:
        st.warning("Username already exists!")
    else:
        st.session_state["users"][username] = hash_password(password)
        st.success("Account created! You can now log in.")

def login_user(username, password):
    hashed = hash_password(password)
    if username in st.session_state["users"] and st.session_state["users"][username] == hashed:
        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.rerun()
    else:
        st.error("Invalid username or password!")

def logout_user():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.info("You have been logged out.")

if not st.session_state["logged_in"]:
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        with st.form("login_form"):
            st.subheader("Login")
            login_user_input = st.text_input("Username", key="login_user")
            login_pass_input = st.text_input("Password", type="password", key="login_pass")
            submit_login = st.form_submit_button("Login")
            if submit_login:
                login_user(login_user_input, login_pass_input)
        

    with signup_tab:
        with st.form("signup_form"):
            st.subheader("Sign Up")
            signup_user_input = st.text_input("Username", key="signup_user")
            signup_pass_input = st.text_input("Password", type="password", key="signup_pass")
            submit_signup = st.form_submit_button("Sign Up")
            if submit_signup:
                signup_user(signup_user_input, signup_pass_input)

    st.stop()  

st.sidebar.header(f"Welcome, {st.session_state['username']}!")
st.sidebar.button("Logout", on_click=logout_user)


@st.cache_data
def get_data():
    return load_data()
df = get_data()
st.sidebar.header("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dataset Overview","Data Sample", "Correlation Heatmap", "Numeric Distributions", "Sales Analysis"]
)

if page == "Dataset Overview":
    st.title("Zara Sales Dashboard")
    st.header("Dataset Overview")
    
    col1, col2, col3, col4, col5, col6, col7 = st.columns(7)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Duplicates", df.duplicated().sum())
    col4.metric("Missing Values", df.isnull().sum().sum())
    col5.metric("Unique Products", df['name'].nunique())
    col6.metric("Total Sales Volume", df['Sales Volume'].sum())
    col7.metric("Average Price", f"${df['price'].mean():.2f}")

#####
elif page == "Data Sample":
    st.header("Dataset Sample")
    st.write("Here's a preview of the Zara sales dataset")
    st.dataframe(df.head())

###
elif page == "Correlation Heatmap":
    st.header("Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(10,6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)


####
elif page == "Numeric Distributions":

    st.header("Numeric Distributions")

    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    selected = st.selectbox("Choose Variable", numeric_cols)

    fig, ax = plt.subplots()
    sns.histplot(df[selected], bins=30, kde=True, ax=ax)
    ax.set_title(f"Distribution of {selected}")
    st.pyplot(fig)

####
elif page == "Sales Analysis":
    st.header("Sales Analysis")
    option = st.sidebar.selectbox(
        "Select Analysis",
        (
            "Sales by Seasonal",
            "Sales by Season",
            "Sales by Section",
            "Sales by Material",
            "Sales by Origin"
        )
    )

    if option == "Sales by Seasonal":
        sales_per_seasonal = df.groupby('Seasonal')['Sales Volume'].sum()
        fig, ax = plt.subplots()
        sales_per_seasonal.plot(kind='bar', ax=ax)
        ax.set_xticks([0,1])
        ax.set_xticklabels(['Non-Seasonal','Seasonal'], rotation=0)
        ax.set_ylabel("Sales Volume")
        st.pyplot(fig)
    
    elif option == "Sales by Season":
        sales_per_season = df.groupby('season')['Sales Volume'].sum().sort_values()
        fig, ax = plt.subplots()
        sales_per_season.plot(kind='bar', ax=ax)
        ax.set_ylabel("Sales Volume")
        ax.set_xlabel("Season")
        st.pyplot(fig)
    
    elif option == "Sales by Section":
        sales_per_section = df.groupby('section')['Sales Volume'].sum().sort_values()
        fig, ax = plt.subplots()
        sales_per_section.plot(kind='bar', ax=ax)
        ax.set_ylabel("Sales Volume")
        ax.set_xlabel("Section")
        st.pyplot(fig)
    
    elif option == "Sales by Material":
        sales_per_material = df.groupby('material')['Sales Volume'].sum().sort_values()
        fig, ax = plt.subplots()
        sales_per_material.plot(kind='bar', ax=ax)
        ax.set_ylabel("Sales Volume")
        ax.set_xlabel("Material")
        st.pyplot(fig)
    
    elif option == "Sales by Origin":
        sales_per_origin = df.groupby('origin')['Sales Volume'].sum().sort_values()
        fig, ax = plt.subplots()
        sales_per_origin.plot(kind='bar', ax=ax)
        ax.set_ylabel("Sales Volume")
        ax.set_xlabel("Origin")
        st.pyplot(fig)