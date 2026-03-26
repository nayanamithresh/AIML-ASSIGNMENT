Assignment (26/02/2026)
Assignment Name: Data Doctor

Description:
Clean a dataset by handling missing values, removing duplicates, and standardizing text.

----------------------------------------

Python Code:

import pandas as pd

data = {
    "Name": ["Nayana", "Rahul", "Nayana", "Sneha", None],
    "Age": [20, 21, 20, None, 22],
    "City": ["Bangalore", "mumbai", "Bangalore", "Delhi", "delhi"]
}

df = pd.DataFrame(data)

df["Name"].fillna("Unknown", inplace=True)
df["Age"].fillna(df["Age"].mean(), inplace=True)
df = df.drop_duplicates()
df["City"] = df["City"].str.lower()

print(df)

----------------------------------------

Explanation:

1. Missing values are handled using fillna().
2. Duplicate rows are removed using drop_duplicates().
3. Text is standardized by converting to lowercase.
4. Data cleaning improves model accuracy.
5. It is important for Logistic Regression and classification tasks.