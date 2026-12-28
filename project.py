import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("product_catalog_DA.csv")
# reading csv file
print(df)

#standerdizing columns name

print(df.columns)
df.columns=df.columns.str.replace(" ","_").str.lower()
print(df.columns)

#fillling mising values
print(df.isna().sum())
df["product_rating"]=df["product_rating"].fillna(5)
print(df.isna().sum())

#convert data type
df["product_id"]=df["product_id"].str.replace("PROD-","").astype(int)
print(df)


# 1. Find the number of products in each category and identify the category with the highest number of products.

k=df["product_category"].value_counts()
print(k)

#2. Find the top 5 brands based on the number of products they have

a=df["brand"].value_counts()
print(a)

#3. Calculate the average, minimum, and maximum Unit Price of all products.
b=df["unit_price"].max()

print(b)

c=df["unit_price"].mean()

print(c)

d=df["unit_price"].min()

print(d)


# 4. Find the 10 most expensive products and display their Product Name, Brand, Category, and Unit Price.


t_20=df.sort_values(by="unit_price",ascending=False).head(10)
print(t_20[["product_name","brand","product_category"]])

# 5. Calculate the average Unit Price and average Product Cost for each category.

data=(df.groupby("product_category")["unit_price"].mean())
print(data)

data=(df.groupby("product_category")["product_cost"].mean())
print(data)

# 6. Create a new Profit column using: Profit = Unit Price − Product Cost. Then find the 10 products with the highest profit.

df["profit"]=df["unit_price"]-df["product_cost"]
print(df)
f=(df.sort_values(by="profit",ascending=False))
print(f.head(10))



# 7. Find all products with a Product Rating greater than 4 and display their Product Name, Category, Unit Price, and Rating.

s=df.sort_values(by="product_rating",ascending=False)
print(s[["product_rating","brand","product_category"]])


# 8. Create a bar chart showing the number of products in each category. Add a suitable title and axis labels.

p=df["product_category"].value_counts()
print(p)
plt.xlabel("product names")
plt.ylabel("numbers of products")
plt.title("number of products in each category")
plt.bar(p.index,p.values)
plt.show()


# q9

x=df["unit_price"]
y=df["product_cost"]

plt.scatter(x,y,s=20,alpha=1)
plt.xlabel("unit price")
plt.ylabel("product cost")
plt.title("comparing relation")
plt.show()

# q10

df["profit"]=df["unit_price"]-df["product_cost"]
avg_profit=df.groupby("product_category")["profit"].mean()

print(avg_profit)
plt.bar(avg_profit.index,avg_profit.values)
plt.title("avg profits of all category")
plt.xlabel("category")
plt.ylabel("there profits")
plt.show()

#electronics and jewelery contribute highest profit and books media lowest 