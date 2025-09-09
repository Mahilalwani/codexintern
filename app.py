import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load csv file using pandas
df=pd.read_csv("C:\\Users\\HP\\Desktop\\codexintern\\task1\\data.csv")
print(df.head())
print(df.columns)
#perform basic analysis
avg_sal=df[" Salary"].mean()
print("Average Salary:",avg_sal)
print("Maximum Salary:",df[" Salary"].max())
print("Minimum Salary:",df[" Salary"].min())
print("Average Experience:",df[" YearsExperience"].mean())

#perform basic data visualization
#bar chart
avg_sal_by_dept=df.groupby(" Department")[" Salary"].mean()

avg_sal_by_dept.plot(kind="bar",color="skyblue",edgecolor="black")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()
#insights=Engineering has the highest average salary, HR the lowest.

#scatter plot
plt.scatter(df[" YearsExperience"],df[" Salary"],color="purple", alpha=0.7)
plt.title("Salary vs Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()
#insights=Salary increases with years of experience i.e. positive correlation.

#Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True),annot=True,cmap='coolwarm',fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
#insights=Strong correlation between Years of Experience and Salary.

#Distribution plot
sns.histplot(df[" Salary"],kde=True,color="green")
plt.title("Salary Distribution")
plt.show()

#box plot
sns.boxplot(x=" Department",y=" Salary",data=df)
plt.title("Salary Distribution ny Department")
plt.show()