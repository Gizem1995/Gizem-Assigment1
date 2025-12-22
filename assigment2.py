
print('Part1')
#1. Product Data:
import numpy as np
product_ids = np.array([1001 , 1002 , 1003 , 1004 , 1005 , 1006 , 1007 , 1008 , 1009 , 1010])
inventory_data = np.array([[50 , 15.5 , 10.99 ],[120, 3.2, 50.5] ,[30,25.0,5.0],[50 , 15.5 , 10.99 ],[120, 3.2, 50.5] ,[30,25.0,5.0],[50 , 15.5 , 10.99 ],[120, 3.2, 50.5] ,[30,25.0,5.0],[30,25.0,5.0]])
#2. Basic Calculations and Attributes:
print("Inventory shape:", inventory_data.shape)
print("Inventory dtype:", inventory_data.dtype)

print("Sum:", inventory_data[:, 0].sum())
Total_Value = inventory_data[:,0] *inventory_data[:,2]
print(Total_Value)
#3. Slicing, Indexing, and Statistics:
extract_value = inventory_data[2:7]
print(extract_value)

avergae_weekly = np.mean(inventory_data[:,1])
print(avergae_weekly)
print(inventory_data[0,2])
print(inventory_data)
print('Part 2')
#1. Boolean Masking (The "Low-Stock" Check):
stock_weeks = inventory_data[:,0] / inventory_data[:,1]
print(stock_weeks)
less_stock = stock_weeks < 4
print(less_stock)
mask = inventory_data[less_stock]
print(mask)
#2. Reshaping and Concatenation (Updating Data):
reorder_quantity = 4 * inventory_data[:,1]
reorder_quantity = np.maximum(reorder_quantity, 0)

reorder_quantity = reorder_quantity.reshape(10,1)
print(reorder_quantity)
new_inventory_data = np.concatenate([inventory_data, reorder_quantity], axis = 1)
print(new_inventory_data)
print('Part3')
#1. Create a DataFrame:
import pandas as pd
df = pd.DataFrame(new_inventory_data, columns=['Stock', 'Sales', 'Cost', 'Reorder Qty'])
selected_columns = df[['Stock', 'Reorder Qty']]
print(selected_columns)
print(df.head(5))