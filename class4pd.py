import numpy as np
import pandas as pd
''''data='{"employee_name": "James", "email":"james@gmail.com", "job_profile":[{"title1":"Team Lead","title2":"Developer"}]}'
df=pd.read_json(data)
print(df.to_json(orient="records"))
url_mcc ='https://en.wikipedia.org/wiki/Mobile_country_code'
dfs =pd.read_html(url_mcc)
print(dfs)
df =pd.read_csv("class3pd.csv")
pd.to_pickle("class3pd.csv")
print(df)'''
df =pd.read_html("visualization.html")
print(df)