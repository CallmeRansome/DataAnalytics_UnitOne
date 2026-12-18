## DataAnalytics_UnitOne

### Context of task
This project explores the relationship between medical insurance charges and various personal attributes, including; BMI, sex, region, dependents and geographical location. The purpose of this project is to provide managers with actionable insights based on the examined patterns and relationships between variables influencing insurance charges. The insights gained through this analysis will drive business decisions regarding cost estimation, considerations of population groupings and pricing models. All results from this analysis will be visualised and a summary will be provided to explain findings.

Problem area

Managers want to understand how recorded medical insurance charges vary with personal attributes and geographic region. Managers also want evidence to support expense planning and identify areas for further investigation

Business Requirements

To understand how different geographical locations, personal and lifestyle factors impact medical insurance cost. The aim being to improve cost estimation and provide cost efficient care. Enabling managers to assess and understand the limitations of historical charge information when considering expenditure planning.

Data Content

The data consist of personal attributes such as age, sex, BMI, covered dependants and smoking status, geographic region and medical insurance charges. The data was gained via the Kaggle database, a proprietary data science platform owned by Google.  The data was then converted into a data frame with pandas.

The dataset consisted of 1338 entries, with 7 columns aligned with the variables we are investigating. Our initial exploration of the dataset did not reveal any duplicate rows, incorrect types with one missing value.



## ETF (Extract, Transfer and Load)
Data was extracted from website repository Kaggle and the file was copied into the environment via the terminal

The data was then imported into the notebook using read_csv.'file_name'

Once within the note book the data was read and cleaned for analysis.

## Descriptive Anaysis
Pandas, matplotlib and Seaborn were used to conduct the analysis on the data.

Copilot was used to support the labelling of the boxplot. Through it I was able to provide more clarity on what the graph was detailing

## Relationship Analysis
The relationship between BMI and charge was investigated with a scatter graph. To further understand this relationship we condisdered whether smoking was a mediating factor

## Geographic Analysis
Investigate whether region posed an influence on the charges incurred by clients we looked at the mean charges across regions and also looked at population levels to ascertain whether the difference could be explained by differing population levels.
From the two bar charts we see that policy holders in the South east have incurred the highest charges and to see whether these charges were reflective of population size we compared population count. Seeing that the population levels reflected the difference in charges it will be important to investigate whether other factors such as regional average age, number of dependents or regional smoker levels also show a similar pattern
