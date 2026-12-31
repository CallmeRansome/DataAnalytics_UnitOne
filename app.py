import streamlit as st
import pandas as pd
from datetime import datetime

#Set up page configuration
st.set_page_config(page_title="NCC Insurance Dashboard", layout="wide")
st.title("Insurance Data Dashboard")

#helper functions
st.cache_data
def load_data():
    df = pd.read_csv("insurance.csv")
    return df
df = load_data()

st.sidebar.header("Filter Data")
selected_region = st.sidebar.multiselect("Select Region", options=df["region"].unique(), default=df["region"].unique())

selected_smoker = st.sidebar.multiselect("Select BMI", options=df['bmi'], default=df['bmi'])
