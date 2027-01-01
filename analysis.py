import pandas as pd


#-------------------------------
#Descriptive Statistics (Charges)
#-------------------------------
def calculate_average_charges(df):
    return df["charges"].mean()

def calculate_charge_median(df):
    return df["charges"].median()

def calculate_charge_max(df):
    return df["charges"].max()

def calculate_charge_min(df):
    return df["charges"].min()

def calculate_charge_std(df):
    return df["charges"].std()

#------------------------------
#Descriptive Statistics (BMI)
#------------------------------

def calculate_average_bmi(df):
    return df["bmi"].mean()

def calculate_avgbmi_region(df):
    return df.groupby("region")
["bmi"].mean()

def calculate_avgbmi_sex(df):
    return df.groupby("sex")
["bmi"].mean()

def calculate_avgbmi_region(df):
    return df.groupby("charge")
["bmi"].mean()


#-------------------------------
# Descriptive Statistics (Average Charge across variables)
#-------------------------------

def calculate_smoker_charge(df):
    return df.groupby("smoker")
["charges"].mean()

def calculate_region_charge(df):
    return df.groupby("region")
["charges"].mean()

def calculate_bmi_charge(df):
    return df.groupby("bmi")
["charges"].mean()
