import pandas as pd

#1. Series
#A one-dimensional labeled array, similar to a single column.

s = pd.Series([10, 20, 30])
print(s)

#=======================================================================
#2. DataFrame
df = pd.DataFrame({
    "Name": ["Amit", "Ravi"],
    "Age": [22, 25]
})
print(df)

#=======================================================================
#3. Create a DataFrame

data = {
    "Name": ["anil", "Ravi", "Ram"],
    "age": [20, 30, 35],
    "City": ["Madanapalli", "Bangalore", "Chittoor"],
    "Salary": [20000, 30000, 40000],
    }
df = pd.DataFrame(data)

print(df)

#=======================================================================
#4. Load and save data

# Read CSV
##df = pd.read_csv("data.csv")
##
### Read Excel
##df = pd.read_excel("data.xlsx")
##
### Read JSON
##df = pd.read_json("data.json")
##
### Save to CSV
##df.to_csv("output.csv", index=False)
##
### Save to Excel
##df.to_excel("output.xlsx", index=False)
##
### Read SQL data
##df = pd.read_sql("SELECT * FROM employees", connection)

#=======================================================================
print("Select Single column")
print(df["Name"])

print("Multiple columns Selection")

print(df[["Name", "age"]])

print ("Se;ect a specific column")

print(df["Name"][0])

print ("Filter rows by name")

print(df[df["Name"] == "anil"])

print(df[df["age"] > 25])

print(df[df["City"] == "Delhi"])
More_Sal = df[df["Salary"] >= 5000]
print(More_Sal)


# AND condition
myFilters = df[(df["age"] > 25) & (df["Salary"] > 30000)]

print(myFilters)

# OR condition
myFilters2 = df[(df["age"] < 25) | (df["Salary"] > 40000)]

print(myFilters2)

# Multiple possible values

possible_values = df[df["City"].isin(["Madanapalli", "Chennai"])]

print(possible_values)

# Exclude a value

Exclude_Value = df[~(df["City"] == "Madanapalli")]
print(Exclude_Value)

Query = df.query("age > 25 and Salary >= 35000")

print(Query)

# Add column
Add =  df["Bonus"] = df["Salary"] * 0.10

print(Add)

# Update column
update_salary = df["Salary"] = df["Salary"] + 2000
print(update_salary)


# Add a conditional column
conditional_Columns = df["Status"] = df["Salary"].apply(
    lambda x: "High" if x >= 40000 else "Low"
)
print(conditional_Columns)

# Rename columns
Rename_columns = df.rename(columns={"Name": "hemanth"}, inplace=True)

print(Rename_columns)
print(df)

# Delete a column
delete_column = df.drop(columns=["age"], inplace=True)
print(delete_column)
print(df)

# Delete rows by index
delete_Row = df.drop(index=[0, 1], inplace=True)
print(delete_Row)
print(df)

##df.isna()                   # Find missing values
##df.isna().sum()             # Count missing values per column
##df.notna()                  # Find non-missing values
##
##df.dropna()                 # Remove rows with missing values
##df.dropna(axis=1)           # Remove columns with missing values
##
##df.fillna(0)                # Replace missing values with 0
##df["Age"] = df["Age"].fillna(df["Age"].mean())
##df["City"] = df["City"].fillna("Unknown")
##
##df.ffill()                  # Fill from previous valid value
##df.bfill()                  # Fill from next valid value


sort_value = df.sort_values("Salary")
print(sort_value)

df.sort_values("Salary", ascending=False)

df.sort_values(
    ["City", "Salary"],
    ascending=[True, False]
)

df.sort_index()
print(df)

#GroupBy and aggregation

# Average salary by city
Group = df.groupby("City")["Salary"].mean()
print(Group)
print(df)

# Total salary by city
Salary_by_city = df.groupby("City")["Salary"].sum()
print("Salary_by_city")
print(df)

# Employee count by city
count_emplayee = df.groupby("City").size()
print(count_emplayee)
print(df)

# Multiple aggregations
multi_agg = df.groupby("City")["Salary"].agg(
    ["count", "sum", "mean", "min", "max"]
)

print(multi_agg)
print(df)


# Multiple columns
Multiple_columns = df.groupby("City").agg({
    "Salary": ["mean", "max"],
})


print(Multiple_columns)
print(df)

# Convert data types
df["Age"] = df["Age"].astype("int64")
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")


#Remove duplicates

df.duplicated()                        # Identify duplicates
df.duplicated().sum()                  # Count duplicates

df.drop_duplicates()                   # Remove duplicate rows
df.drop_duplicates(subset=["Name"])    # Based on Name
df.drop_duplicates(
    subset=["Name"], keep="last"
)


#Merge, join, and concatenate
#These operations combine datasets.

#merge() — combine using matching keys

result = pd.merge(
    employees,
    departments,
    on="DeptID",
    how="inner"
)
#Common types: inner, left, right, outer.

concat() — stack DataFrames


result = pd.concat(
    [df1, df2],
    axis=0,
    ignore_index=True
)
Use axis=0 for rows and axis=1 for columns.

#join() — combine using indexes by default

result = df1.join(df2, how="left")


#Pivot tables and reshaping

# Pivot table
pd.pivot_table(
    df,
    values="Salary",
    index="City",
    aggfunc="mean"
)

# Reshape wide to long
pd.melt(
    df,
    id_vars=["Name"],
    value_vars=["Age", "Salary"],
    var_name="Metric",
    value_name="Value"
)

# Reshape using pivot
df.pivot(
    index="Name",
    columns="City",
    values="Salary"
)


#Useful statistical operations

df["Salary"].sum()
df["Salary"].mean()
df["Salary"].median()
df["Salary"].mode()
df["Salary"].min()
df["Salary"].max()
df["Salary"].std()
df["Salary"].var()
df["Salary"].quantile(0.75)
df["City"].value_counts()
df["City"].nunique()
df.corr(numeric_only=True)































































































