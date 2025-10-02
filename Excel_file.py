import pandas as pd

employee_data={
    'Id No':[1,2,3,4,5,6,7,8,9,10],
    'Name':['Akhtar','Aman','Rohit','Peter','Rahul','Amit','Sabir','Guptil','Danish','Imran'],
    'Age':[22,22,24,28,20,30,25,28,21,15],
    'City':['Surat','Bardoli','Navsari','New York','Bharuch','Surat','Ankleshvar','Ahmadabad','MUmbai','Pune'],
    'Salary':[40000,30000,35000,50000,28000,52000,45500,55000,20000,35000]
}

# create pandas dataframe
df=pd.DataFrame(employee_data)

# define file name
file_name='mydata.xlsx'

# write dataframe to excel
df.to_excel(file_name, index=False)

print("Excel file has been created successfully!")