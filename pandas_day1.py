import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Aman"],
    "Age": [21, 22, 23],
    "Salary": [30000, 40000, 50000]
}

df = pd.DataFrame(data)

print(df)