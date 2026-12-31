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

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Healthy Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

df["BMI"] = df["bmi"].apply(classify_bmi)


def classify_smoker(smoker):
    if smoker == "yes":
        return ("Smoker")
    else:
        return "Non-Smoker"

df['smoker'] = df["smoker"].apply(classify_smoker)

def classify_gender(sex):
    if sex == "female":
        return "female"
    else:
        return "male"
df['gender'] = df['sex'].apply(classify_gender)

def classify_region(region):
    if region == "northeast":
        return "North East"
    elif region == "northwest":
        return "North West"
    elif region == "southeast":
        return "South East"
    else:
        return "South West"
df['region'] = df["region"].apply(classify_region)

st.sidebar.header("Filters")

selected_bmi = st.sidebar.selectbox(
    "Select BMI Category",
    [
        "All BMI Categories",
        "Underweight",
          "Healthy Weight",
          "Overweight",
          "Obese"
          ]
)

selected_smoker = st.sidebar.selectbox(
    "Select Smoking Status",
    [
        "Smoker",
        "Non-Smoker"
    ]
)

selected_gender = st.sidebar.selectbox(
    "Select Client Gender",
    [
        "Female",
        "Male"
    ]
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    [
        "Select All Regions",
        "North East",
        "North West",
        "South East",
        "South West"

    ]
)
