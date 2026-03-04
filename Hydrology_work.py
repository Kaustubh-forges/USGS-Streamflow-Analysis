#-------------------------- USGS Streamflow Analysis ------------------------------
# Modules Imported
import pandas as p
import matplotlib.pyplot as plt

# Reads csv
read_file=p.read_csv("daily.csv")

'''
print(read_file)
print(read_file.head()) # Prints the first five rows since a number is not specified
print(read_file.info()) # Prints summary of each column.
print(read_file.describe()) # Prints descriptive statistics of each column. Includes max, min, std, etc...
'''
# Removes columns from table
read_file.pop("x")
read_file.pop("y")
read_file.pop("id")
read_file.pop("parameter_code")
read_file.pop("time_series_id")
read_file.pop("monitoring_location_id")
read_file.pop("statistic_id")
read_file.pop("approval_status")
read_file.pop("qualifier")
read_file.pop("last_modified")
print(read_file) # Prints to verify popping worked

read_file["time"]=p.to_datetime(read_file["time"],format="%Y-%m-%d") # Changes the date column from string to date-time object

#print(read_file.dtypes) Checks if date column is of datetime type

read_file.set_index("time",inplace=True) # Sets the time as index
print(read_file) # Verifies that index was set  correctly

# checks for missing values
missing_value_check=p.isnull(read_file)
count_of_missing_values=missing_value_check.sum()
print(count_of_missing_values) # Checks that no values are missing


# Detects and notes rows with  negative values
negative_rows=read_file[read_file["value"]<0]
if negative_rows.empty:
    pass
else:
    print("negative values detected\n\n")
    print(negative_rows)


print(f"The mean of all values: {read_file["value"].mean()}") # Prints mean of all discharge values
print(f"The max value: {read_file["value"].max()}") # Prints the max discharge value
print(f"The min value: {read_file["value"].min()}") # Prints the smallest discharge value
print(f"The standard deviation: {read_file["value"].std()}") # Prints the standard deviation


# Sets up the graph type + first graph
plt.style.use('fivethirtyeight')
plt.figure(figsize=(13, 8)) # Decides graph size
plt.plot(read_file['value'], label='Discharge') # Sets the "values" column as the y-axis and "time" column as x_axis
plt.xlabel('time') # Notes x-axis label
plt.ylabel('value(ft^3/s)') # Notes y-axis label
plt.title('Time Series Plot for discharge') # Notes graph title
# Displays graph
plt.legend()
plt.show()

# Generates new Dataframe that contains monthly data
monthly_stats=p.DataFrame(read_file.index.month_name()) # .month_name() gathers the years from
# previous dataframe and converts them to their word equivalent.
monthly_stats.set_index("time",inplace=True)
monthly_stats["value"]=read_file["value"].values # We do this because indexes do not match, so we copy values column purely based on values

# Takes out and separates rows for each month
January_rows=monthly_stats[monthly_stats.index=="January"]
February_rows=monthly_stats[monthly_stats.index=="February"]
March_rows=monthly_stats[monthly_stats.index=="March"]
April_rows=monthly_stats[monthly_stats.index=="April"]
May_rows=monthly_stats[monthly_stats.index=="May"]
June_rows=monthly_stats[monthly_stats.index=="June"]
July_rows=monthly_stats[monthly_stats.index=="July"]
August_rows=monthly_stats[monthly_stats.index=="August"]
September_rows=monthly_stats[monthly_stats.index=="September"]
October_rows=monthly_stats[monthly_stats.index=="October"]
November_rows=monthly_stats[monthly_stats.index=="November"]
December_rows=monthly_stats[monthly_stats.index=="December"]

# Creates a dictionary and stores the monthly mean
better_monthly_data_dict={
    "Months":["January","February","March","April","May","June","July","August","September","October","November","December"],
    "Mean":[January_rows["value"].mean(),February_rows["value"].mean(),March_rows["value"].mean(),April_rows["value"].mean(),May_rows["value"].mean(),June_rows["value"].mean(),July_rows["value"].mean(),August_rows["value"].mean(),September_rows["value"].mean(),October_rows["value"].mean(),November_rows["value"].mean(),December_rows["value"].mean()]
}

# Converts dictionary into dataframe
Better_data=p.DataFrame(better_monthly_data_dict)

print(Better_data) # Verifies conversion

# Pulls out month that saw highest mean value
highest_mean_value=Better_data[Better_data["Mean"]==max(Better_data["Mean"])]
print(highest_mean_value)



# 7-day rolling average
read_file.rolling(window=0)
read_file["Rolling7"]=read_file["value"].rolling(7).mean()
print(read_file)

# 30-day rolling average

read_file["Rolling30"]=read_file["value"].rolling(30).mean()
print(read_file)

# Plot for 7-day rolling average
plt.figure(figsize=(13, 8))
plt.plot(read_file['Rolling7'], label='Rolling mean')
plt.xlabel('time')
plt.ylabel('value(ft^3/s)')
plt.title('7-day Rolling mean plot')
plt.legend()
plt.show()

#Plot for 30-day rolling average
plt.figure(figsize=(13, 8))
plt.plot(read_file['Rolling30'], label='Rolling mean')
plt.xlabel('time')
plt.ylabel('value(ft^3/s)')
plt.title('30-day Rolling mean plot')
plt.legend()
plt.show()

# Pulls out rows with 10 highest discharges
top10_highest_discharge=read_file.nlargest(10,"value")
print(top10_highest_discharge)

# Pulls out rows with 10 lowest discharges
top10_lowest_discharge=read_file.nsmallest(10,"value")
print(top10_lowest_discharge)

# Groups discharge by year
yearly_stats=p.DataFrame(read_file.index.year)
yearly_stats.set_index("time",inplace=True)
yearly_stats["value"]=read_file["value"].values

year_2025_rows=yearly_stats[yearly_stats.index==2025] # Pulls out rows where year is 2025
year_2026_rows=yearly_stats[yearly_stats.index==2026] # Pulls out rows where year is 2026

# Creates dictionary with yearly means
better_yearly_data_dict={
       "Year":[2025,2026],
     "Mean Discharge":[year_2025_rows["value"].mean(),year_2026_rows["value"].mean()]
 }

better_yearly_data=p.DataFrame(better_yearly_data_dict)
print(better_yearly_data)

# Plots the yearly mean discharge
plt.figure(figsize=(13, 8))
plt.plot(better_yearly_data["Mean Discharge"], label='Yearly mean')
plt.xlabel('time')
plt.ylabel('value(ft^3/s)')
plt.title('Yearly Mean Discharge')
plt.legend()
plt.show()

