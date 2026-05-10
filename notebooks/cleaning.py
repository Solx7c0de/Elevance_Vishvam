import pandas as pd
import numpy as np
import re

df = pd.read_csv("data/job_descriptions.csv", low_memory=False)

# fix column names
df.columns = df.columns.str.strip().str.replace(' ', '_')

# salary - extract the lower number from range like "$50,000 - $80,000"
def parse_salary(s):
    nums = re.findall(r'\d+', str(s))
    return int(nums[0]) * 1000 if nums else np.nan

df['Salary_Min'] = df['Salary_Range'].apply(parse_salary)

# experience - just grab first number
def parse_experience(s):
    nums = re.findall(r'\d+', str(s))
    return int(nums[0]) if nums else np.nan

df['Experience_Num'] = df['Experience'].apply(parse_experience)

# date stuff
df['Job_Posting_Date'] = pd.to_datetime(df['Job_Posting_Date'], errors='coerce')
df['Posting_Month'] = df['Job_Posting_Date'].dt.month
df['Posting_Year'] = df['Job_Posting_Date'].dt.year

# helper columns needed for task filters
df['Company_Vowels'] = df['Company'].apply(lambda x: sum(1 for c in str(x).lower() if c in 'aeiou'))
df['Contact_Ends_Vowel'] = df['Contact_Person'].str.strip().str[-1].str.lower().isin(list('aeiou'))
df['Title_Word_Count'] = df['Job_Title'].str.split().str.len()
df['Title_Char_Count'] = df['Job_Title'].str.len()
df['Company_Name_Len'] = df['Company'].str.len()

df.to_csv("jobs_clean.csv", index=False)
print(df.shape)
print(df['Salary_Min'].describe())