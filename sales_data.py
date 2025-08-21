import numpy as np
import pandas as pd
import os
# Merging 12 month sales data into a single file
path = "E:\\analysis\\sales_data\\"
files = os.listdir(path)
print(files)
csv_files = [f for f in files if f.endswith(".csv")]
df = pd.concat((pd.read_csv(os.path.join(path, f)) for f in csv_files), ignore_index=True)
df.to_csv("merged_12_months.csv", index=False)
df.head()
all_data=pd.read_csv("12_months.csv")
all_data.head
# Clean up the data
nan_df=all_data[all_data.isna().any(axis=1)]
nan_df.head()

all_data=all_data.dropna(how='all')
all_data.head()
## This line remove the Or error in the dataSet!
all_data = all_data[all_data['Order Date'].str[0:2]!='Or']
all_data['Quantity Ordered']=pd.to_numeric(all_data['Quantity Ordered'])
all_data['Price Each']=pd.to_numeric(all_data['Price Each'])
all_data.head()
## Add the new row in csv file which is integer

all_data['Month'] = all_data['Order Date'].str[0:2]
all_data['Month']=all_data['Month'].astype('int32')
all_data.head()
#Add the sales column
all_data['Sales']=all_data['Quantity Ordered'] * all_data['Price Each']
all_data.head()
# Add city column
 ## maximum sales month
def get_city(address):
    return address.split(',')[1]
def get_state(address):
    return address.split(',')[2]
 all_data['City']=all_data['Purchase Address'].apply(lambda x:f"{get_city(x)+'' +get_state(x)})")


all_data.head()
## Graph by matplotib
import matplotlib.pyplot as plt

months=range(1,13)
plt.bar(months,result['Sales'])
plt.xticks(months)
plt.ylabel('Sales in USD ($)')
plt.xlabel('Month number')
plt.show()

#Which City has Highest sales
result = all_data.groupby('City').sum()
result.head()
import matplotlib.pyplot as plt

city=[city for city, df in all_data.groupby('City')]
plt.bar(city,result['Sales'])
plt.xticks(city,rotation='vertical',size=8)
plt.ylabel('Sales in USD ($)')
plt.xlabel('city name')
plt.show()

#DAte and time and minutes
all_data['Order Date']=pd.to_datetime(all_data['Order Date'])
all_data['Hours']= all_data['Order Date'].dt.hour
all_data['Minutes']= all_data['Order Date'].dt.minute
all_data.head()
# Group data by Hours and count sales
hourly_orders = all_data.groupby('Hours').count()

# x = index (hours), y = one of the columns (like Order ID)
hours = hourly_orders.index
orders = hourly_orders['Order ID']   # or any column to count

# Plot
plt.plot(hours, orders)
plt.xticks(hours)
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Orders")
plt.title("Orders by Hour")
plt.grid(True)
plt.show()
## Check which are products most often sold together 
# Only keep rows where Order ID is duplicated (i.e., multiple products in same order)
df_together = all_data[all_data['Order ID'].duplicated(keep=False)].copy()

# Group by Order ID and join product names
df_together['Grouped'] = df_together.groupby('Order ID')['Product'].transform(lambda x: ','.join(x))

# Drop duplicates so each order appears once
df_together = df_together[['Order ID', 'Grouped']].drop_duplicates()

df_together.head(20)
combo_count = df_dup['Grouped'].value_counts().head(10)

plt.figure(figsize=(10,5))
colors = plt.cm.cool(range(len(combo_count)))   # choose palette
combo_count.plot(kind='bar', color=colors)

plt.xlabel("Product Combinations")
plt.ylabel("Number of Orders")
plt.title("Top 10 Product Combinations Sold Together")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
# list of items
from itertools import combinations
from collections import Counter

count=Counter()

for row in df_together['Grouped']:
    row_list=row.split(',')
    count.update(Counter(combinations(row_list,2)))

for key,  value in count.most_common(10):
    
    print(key,value)
# Most of the sold Product
# Count occurrences of each product
product_count = all_data['Product'].value_counts()

print(product_count.head(10))  # Top 10 most sold products

# Count occurrences of each product
product_count = all_data['Product'].value_counts().head(10)

# Color palette
colors = plt.cm.viridis(range(len(product_count)))

# Plot
plt.figure(figsize=(10,6))
product_count.plot(kind='bar', color=colors)

plt.xlabel("Products")
plt.ylabel("Number of Orders")
plt.title("Top 10 Most Sold Products")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

