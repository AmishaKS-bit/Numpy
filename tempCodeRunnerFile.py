import numpy as np
import pandas as pd
data='{"employee_name": "James", "email":"james@gmail.com", "job_profile":[{"title1":"Team Lead","title2":"Developer"}]}'
df=pd.read_json(data)
print(df)