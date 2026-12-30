import pandas as pd

employees_df = pd.DataFrame([
    ['1', 'Fares', 32, True],
    ['2', 'Elena', 23, False],
    ['3', 'Doug', 40, True]
])

employees_df.columns = ['id', 'name', 'age', 'decision']

print(employees_df)
'''
  id   name  age  decision
0  1  Fares   32      True
1  2  Elena   23     False
2  3   Doug   40      True
'''

print(employees_df[['name', 'age']]) # column selection by column name
'''
    name  age
0  Fares   32
1  Elena   23
2   Doug   40
'''
print(employees_df.iloc[:,3]) #column selection by slicing
'''
0     True
1    False
2     True
Name: decision, dtype: bool
'''
print(employees_df.iloc[1:3,:]) #row selection by slicing
'''
  id   name  age  decision
1  2  Elena   23     False
2  3   Doug   40      True
'''
print(employees_df[employees_df.age>30]) #selection by what's in the dataframe
'''
  id   name  age  decision
0  1  Fares   32      True
2  3   Doug   40      True
'''
print(employees_df[(employees_df.age<35)&(employees_df.decision==True)])
'''
  id   name  age  decision
0  1  Fares   32      True
'''