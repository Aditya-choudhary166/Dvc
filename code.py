# import pandas as pd
# import os
# data={'Name':['Anshul','Adi','Daya','vikrant'],
#      'Age': [20,21,22,23],
#      'city':['delhi','mumbai','banglore','jaipur']
# }
# df=pd.DataFrame(data)
# data_dir='data'
# os.mkdirs(data_dir,exist_ok=True)

# file_path=os.path.join(data_dir,'data.csv')
# df.to_csv(file_path,index=False)
# print(f"Csv saved to{file_path}")
import pandas as pd
import os

data={'Name':['Anshul','Vikrant','Satyarth'],
      'Age':[20,21,22],
      'City':['Delhi','Mumbai','alwar']
      }

df=pd.DataFrame(data)

new_row={'Name': 'ankit','age':45,'city':'gurugram'}
# df.loc[len[(df.index)]]=new_row
df.loc[len(df.index)] = new_row


data_dir='data'
os.makedirs(data_dir, exist_ok=True)

file_path=os.path.join(data_dir,'data.csv')
df.to_csv(file_path, index=False)
print(f"CSV saved to {file_path}")