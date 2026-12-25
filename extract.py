import pandas as pd

print("extract data")

data ={
    'Id':[100,101,102],
    'Name':['Rahul','Raj','Pavan'],
    'Age':[30,32,33]
}

df= pd.DataFrame(data)

print(df)