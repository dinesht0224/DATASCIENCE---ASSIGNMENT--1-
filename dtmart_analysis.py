import pandas as pd, numpy as np, warnings; warnings.filterwarnings("ignore")

df = pd.DataFrame({"OrderID":range(1,21),"Date":["01-01-2023","05-01-2023","10-01-2023","15-01-2023","20-01-2023","25-01-2023","01-02-2023","05-02-2023","10-02-2023","15-02-2023","20-02-2023","25-02-2023","01-03-2023","05-03-2023","10-03-2023","15-03-2023","20-03-2023","25-03-2023","28-03-2023","30-03-2023"],"Category":["Electronics","Clothing","Groceries","Electronics","Furniture","Clothing","Groceries","Electronics","Furniture","Clothing","Groceries","Electronics","Clothing","Furniture","Groceries","Electronics","Clothing","Furniture","Groceries","Electronics"],"Product":["Laptop","T-Shirt","Rice","Phone","Chair","Jeans","Wheat","Tablet","Table","Jacket","Oil","Camera","Shirt","Sofa","Sugar","Monitor","Dress","Bed","Salt","Headphones"],"Region":["North","South","East","West","North","South","East","West","North","South","East","West","North","South","East","West","North","South","East","West"],"Segment":["Consumer","Corporate","Consumer","Home Office","Corporate","Consumer","Home Office","Corporate","Consumer","Home Office","Corporate","Consumer","Corporate","Home Office","Consumer","Corporate","Consumer","Home Office","Corporate","Consumer"],"Quantity":[2,5,10,1,3,7,15,2,1,4,20,3,6,2,12,1,8,1,25,2],"Price":[50000,800,60,15000,5000,1200,40,25000,8000,3000,90,20000,900,35000,50,18000,1500,45000,30,3500],"Discount":[0.1,0.05,0.0,0.15,0.2,0.1,0.0,0.1,0.05,0.2,0.0,0.1,0.05,0.15,0.0,0.1,0.2,0.05,0.0,0.1]})

df["Date"]=pd.to_datetime(df["Date"],format="%d-%m-%Y"); df["month"]=df["Date"].dt.month
df["Sales"]=df["Quantity"]*df["Price"]*(1-df["Discount"]); df["Profit"]=df["Sales"]*0.2

print("="*40,"PANDAS OPERATIONS","="*40)
print("\n1. Sales Summary:\n",df[["Quantity","Price","Sales","Profit"]].describe().round(2))
print("\n2. Sales & Profit by Category:\n",df.groupby("Category")[["Sales","Profit","Quantity"]].sum().round(2))
print("\n3. Pivot - Region vs Category (Sales):\n",df.pivot_table("Sales","Region","Category","sum",fill_value=0).round(2))

print("\n"+"="*40,"NUMPY OPERATIONS","="*40)
sales,profit,qty=df["Sales"].values.astype(float),df["Profit"].values.astype(float),df["Quantity"].values.astype(float)
print(f"\n1. Stats — Sales Mean:{np.mean(sales):.2f}  Std:{np.std(sales):.2f}  Percentiles(25,50,75):{np.percentile(sales,[25,50,75]).round(2)}")
df["sales_z"]=(sales-np.mean(sales))/np.std(sales); df["sales_norm"]=(sales-sales.min())/(sales.max()-sales.min())
print("\n2. High Sales Outliers (|z|>1):\n",df[df["sales_z"].abs()>1][["Category","Product","Sales","sales_z"]].round(2).to_string(index=False))
print(f"\n3. Weighted Avg Price:{np.average(df['Price'].values,weights=qty):.2f}  Cumulative Sales:{np.cumsum(df.groupby('month')['Sales'].sum().values).round(2).tolist()}")
