bmi_bands = {
    "Underweight": (0,18.5),
    "Healthy Weight": (18.5,25),
    "Overweight": (25,30),
    "Obese" :(30,float("inf"))
}



def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Healthy Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"
