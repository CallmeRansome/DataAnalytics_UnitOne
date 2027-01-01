import streamlit as st
import pandas as pd

from bmi_utils import classify_bmi
from region_utils import classify_region


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="NCC Insurance Dashboard",
    layout="wide"
)

st.title("Insurance Data Dashboard")


# ----------------------------------
# LOAD DATA
# ----------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("insurance.csv")


df = load_data().copy()


#-----------------------------------
#DATA CLEANING
#-----------------------------------

df["charges"] = df["charges"].round(2)

# ----------------------------------
# HELPER FUNCTIONS
# ----------------------------------

def classify_smoker(smoker):
    if smoker == "yes":
        return "Smoker"
    else:
        return "Non-Smoker"


def classify_gender(sex):
    if sex == "female":
        return "Female"
    else:
        return "Male"


# ----------------------------------
# CREATE CLASSIFICATION COLUMNS
# ----------------------------------

# Keep numerical BMI and add its classification
df["bmi"] = df["bmi"].apply(classify_bmi)

# Update existing region column
df["region"] = df["region"].apply(classify_region)

# Update existing smoking column
df["smoker"] = df["smoker"].apply(classify_smoker)

# Update existing sex column
df["sex"] = df["sex"].apply(classify_gender)


# ----------------------------------
# SIDEBAR FILTERS
# ----------------------------------

st.sidebar.header("Filters")


# BMI Filter
selected_bmi = st.sidebar.selectbox(
    "Select BMI Category",
    ["All Categories"] +
    sorted(df["bmi"].dropna().unique().tolist())
)


# Region Filter
selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All Regions"] +
    sorted(df["region"].dropna().unique().tolist())
)


# Smoking Filter
selected_smoker = st.sidebar.selectbox(
    "Select Smoking Status",
    [
        "All Smoking Statuses",
        "Smoker",
        "Non-Smoker"
    ]
)


# Gender Filter
selected_gender = st.sidebar.selectbox(
    "Select Client Gender",
    [
        "All Genders",
        "Female",
        "Male"
    ]
)


# ----------------------------------
# APPLY FILTERS
# ----------------------------------

filtered_df = df.copy()


# BMI Filter
if selected_bmi != "All Categories":
    filtered_df = filtered_df[
        filtered_df["bmi"] == selected_bmi
    ]


# Region Filter
if selected_region != "All Regions":
    filtered_df = filtered_df[
        filtered_df["region"] == selected_region
    ]


# Smoking Filter
if selected_smoker != "All Smoking Statuses":
    filtered_df = filtered_df[
        filtered_df["smoker"] == selected_smoker
    ]


# Gender Filter
if selected_gender != "All Genders":
    filtered_df = filtered_df[
        filtered_df["sex"] == selected_gender
    ]





# ----------------------------------
# DISPLAY RESULTS
# ----------------------------------

st.subheader("Filtered Insurance Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)


# ----------------------------------
# DASHBOARD METRICS
# ----------------------------------

st.metric(
    "Total Clients",
    len(filtered_df)
)
