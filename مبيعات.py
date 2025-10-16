import pandas as pd
import numpy as np  
lst=np.array(pd.read_html('SLSCARD08.html')[3:-1]).reshape(29,9)
a=[]
df=pd.DataFrame(lst,columns=lst[0])[1:]
a.append(df)
for i in range(2,288):
    b=np.array(pd.read_html(f'SLSCARD08Page{i}.html')[1:-1])
    b=b.reshape(len(b),9)
    df=pd.DataFrame(b,columns=lst[0])
    a.append(df)
aray=np.array(pd.read_html('SLSCARD08Page288.html')[1:-2])
aray=aray.reshape(len(aray),9)
df=pd.DataFrame(aray,columns=lst[0])
a.append(df)
final_file=pd.concat(a)
final_file.to_csv('sales.csv')