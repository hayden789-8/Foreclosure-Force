
############### 1 ############################
#potential 1st question code
#pandas to read the CSV file and calculate yearly forfeiture totals
import pandas as pd 

#matplotlib to create a line graph
import matplotlib.pyplot as plt 

#read CSV file
#data=pd.read_csv("Data/state_of_iowa_forfeiture_cases_957_rows.csv")
from pathlib import Path
file_path=Path(__file__).resolve().parent/"Data"/"state_of_iowa_forfeiture_cases_957_rows.csv"
data=pd.read_csv(file_path)

#keep cases closed from 2017-2025 to compare,removes 2003/2027 from the graph
data=data[(data["fiscal_year_closed"]>=2017)&(data["fiscal_year_closed"]<=2026)]

#group cases by their closing year and add the money forfeited 
yearly_totals=data.groupby("fiscal_year_closed")["total_money_forfeited"].sum()

#print yearly totals with commas, :.0f removes decimal places
print("Total Money Forfeited by Year:")
for year,money in yearly_totals.items():
    print(f"{year:.0f}: ${money:,.0f}")

#line graph fiscal years and their total forfeiture amounts, marker adds a dot at each year
plt.plot(yearly_totals.index,yearly_totals.values,marker="o")

#graph title and label both axes 
plt.title("Total Money Forfeited in Iowa (2017-2026)")
plt.xlabel("Fiscal Year Closed")
plt.ylabel("Total Money Forfeited ($)")

#y-axis to display dollar signs and commas
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x,pos:f"${x:,.0f}"))

#display 2017-2026 x-axis
plt.xticks(range(2017,2027))

#gridlines to make it easier to compare 
plt.grid(True)

#spacing for title and labels 
plt.tight_layout()

#completed line graph

#graph 2
#group forfeiture cases by fiscal year closed and count number of IDs
yearly_cases=data.groupby("fiscal_year_closed")["case_id"].nunique()

#number forfeiture cases closed each year
print("\nTotal Forfeiture Cases Closed by Year:")
for year,cases in yearly_cases.items():
    print(f"{year:.0f}: {cases:,} cases")

plt.figure()

#bar graph with fiscal years on the x-axis/number of cases on the y-axis
plt.bar(yearly_cases.index,yearly_cases.values,color="steelblue",edgecolor="black")

#title/axis labels 
plt.title("Number of Forfeiture Cases Closed in Iowa (2017-2026)")
plt.xlabel("Fiscal Year Closed")
plt.ylabel("Number of Cases Closed")

#fiscal year from 2017-2026 x-axis
plt.xticks(range(2017,2027))

#horizontal gridlines
plt.grid(axis="y")

#spacing
plt.tight_layout()



################# 2 #########################

#compare the forfeitere amounts between different counties in Iowa
import matplotlib.pyplot as plt
import pandas as pd

# 1.get data set from file
df = pd.read_csv("Data/state_of_Iowa_forfeiture_cases_957_rows.csv")

# 2. make sure columns names are correct for forfeiture amounts
#print(df.columns)

# 3. group by county and sum the forfeiture amounts
county_forfeitures = (
    df.groupby("county_name")["total_money_forfeited"].sum().reset_index()
)

#4.make bar graph to compare forfeiture amounts by county
county_forfeitures = county_forfeitures.sort_values(
    by="total_money_forfeited", ascending=False
).head(10)

plt.figure(figsize=(12, 6))
plt.bar(
    county_forfeitures["county_name"],
    county_forfeitures["total_money_forfeited"],
    color="steelblue",
    edgecolor="black",
)

#5.edit graph title and labels
plt.title("Top 10 Counties by Total Money Forfeited in Iowa")
plt.xlabel("County")
plt.ylabel("Total Money Forfeited ($ in Millions)")
plt.xticks(rotation=45, ha="right") # rotate for readability
plt.tight_layout()

# 6. Save and display the plot
plt.savefig("county_forfeitures_bar_graph.png", dpi=300)





#################Task 3#########################
#Put task 3 code before the plt.show() command to display the graph

#compare the number of forfeiture cases to the average
#amount of money forfeited per case in each county

import numpy as np
from scipy.stats import chi2_contingency

#read the original CSV file
df = pd.read_csv(file_path)

#remove missing data needed for the analysis
df = df.dropna(subset=["case_id", "county_name",
                       "total_money_forfeited"])

#group data by county, count cases, and calculate average money
county_data = df.groupby("county_name").agg(
    case_count=("case_id", "nunique"),
    average_money=("total_money_forfeited", "mean")
).reset_index()

#print the number of cases and average money for each county
print("\nForfeiture Cases and Average Money by County:")
print(county_data.to_string(index=False))

#store the independent and dependent variables
x = county_data["case_count"]
y = county_data["average_money"]


################# Data Fitting #########################

#use linear regression to find the slope and intercept
slope, intercept = np.polyfit(x, y, 1)

#calculate the line of best fit using y = mx + b
x_fit = np.linspace(x.min(), x.max(), 100)
y_fit = slope * x_fit + intercept

#calculate predicted values
y_predicted = slope * x + intercept

#calculate R-squared to determine how well the line fits
ss_residual = np.sum((y - y_predicted)**2)
ss_total = np.sum((y - np.mean(y))**2)
r_squared = 1 - (ss_residual / ss_total)

#print the data fitting results
print("\nLinear Data Fitting Results:")
print(f"Slope: {slope:.4f}")
print(f"Intercept: {intercept:.4f}")
print(f"R-squared: {r_squared:.6f}")


################# Scatter Plot #########################

#create a scatter plot comparing each county
plt.figure(figsize=(12, 6))

plt.scatter(
    x, y,
    color="steelblue",
    edgecolor="black",
    alpha=0.7,
    label="County Forfeiture Data"
)

#add the line of best fit to the scatter plot
plt.plot(
    x_fit, y_fit,
    color="red",
    linewidth=2,
    label=f"Linear Fit (R² = {r_squared:.6f})"
)

#identify the five counties with the highest average amounts
highest_counties = county_data.nlargest(5, "average_money")

#print the five counties with the highest average amounts
print("\nTop 5 Counties by Average Money Forfeited:")
print(highest_counties.to_string(index=False))

#label these counties on the scatter plot
for index, row in highest_counties.iterrows():
    plt.annotate(
        row["county_name"],
        (row["case_count"], row["average_money"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

#add graph title and axis labels
plt.title("Number of Forfeiture Cases vs. Average Money Forfeited")
plt.xlabel("Number of Forfeiture Cases")
plt.ylabel("Average Money Forfeited per Case ($)")

#format the y-axis with dollar signs and commas
plt.gca().yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, pos: f"${x:,.0f}")
)

#add legend, gridlines, and spacing
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

#save the scatter plot
plt.savefig("county_forfeitures_scatter_plot.png", dpi=300)


################# Chi-Squared Test #########################

#calculate the median case count and average money
median_cases = county_data["case_count"].median()
median_money = county_data["average_money"].median()

#print the medians used to separate the categories
print("\nMedian Values:")
print(f"Median Case Count: {median_cases:.2f}")
print(f"Median Average Money: ${median_money:,.2f}")

#separate counties into high and low case count categories
county_data["case_category"] = np.where(
    county_data["case_count"] > median_cases,
    "High Case Count",
    "Low Case Count"
)

#separate counties into high and low forfeiture categories
county_data["money_category"] = np.where(
    county_data["average_money"] > median_money,
    "High Average Money",
    "Low Average Money"
)

#create a contingency table showing the observed values
observed = pd.crosstab(
    county_data["case_category"],
    county_data["money_category"]
)

#print the observed values
print("\nObserved Values:")
print(observed)

#perform the Pearson chi-squared test of independence
chi_squared, p_value, dof, expected = chi2_contingency(
    observed, correction=False
)

#print the expected values
print("\nExpected Values:")
print(pd.DataFrame(
    expected,
    index=observed.index,
    columns=observed.columns
))

#set the significance level at 5%
alpha = 0.05

#print the chi-squared test results
print("\nChi-Squared Test Results:")
print(f"Chi-Squared Statistic: {chi_squared:.4f}")
print(f"Degrees of Freedom: {dof}")
print(f"P-value: {p_value:.4f}")
print(f"Significance Level: {alpha}")

#check that the expected counts are large enough
if np.any(expected < 5):
    print("Warning: Some expected counts are less than 5.")

#compare the p-value to the significance level
if p_value < alpha:
    print("Reject the null hypothesis.")
    print("There is a statistically significant association "
          "between the case count and average forfeiture categories.")
else:
    print("Fail to reject the null hypothesis.")
    print("There is insufficient evidence of a statistically "
          "significant association between the categories.")


#display all three task graphs
plt.show()


