import pandas as pd

df = pd.read_csv('./data/iris.csv')

print(df)
print(f'df.head() is {df.head()}')
print(f'df.columns is {df.columns}')
print(f'df.shape is {df.shape}')