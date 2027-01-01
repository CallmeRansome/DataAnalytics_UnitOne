region = {
    "northeast": "North East",
    "northwest": "North Wesst",
    "southeast": "South East",
    "southwest": "South West"
}



def classify_region(region):
    if region == "northeast":
        return "North East"
    elif region == "northwest":
        return "North West"
    elif region == "southeast":
        return "South East"
    else:
        return "South West"
