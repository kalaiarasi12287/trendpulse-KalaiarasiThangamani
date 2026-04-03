import json
import numpy as np
import pandas as pd

# Step - 1 — Load the JSON File
#------------------------------

file_name = "data/trends_20260403.json"

# Read the JSON file from the data/ folder 

with open(file_name,"r") as f:
    data = json.load(f)

# Load JSON file to DataFrame

df=pd.DataFrame(data)

# Print how many rows were loaded

print(f"Number of rows loaded : {len(df)}")

# Step - 2 — Clean the Data
#------------------------------

# Copy the df 

df_copy = df.copy()

# Duplicates — remove any rows with the same post_id

df_copy = df_copy.drop_duplicates(subset="post_id")

# Missing values — drop rows where post_id, title, or score is missing

df_copy = df_copy.dropna(subset=["post_id","title","score"])

# Data types — make sure score and num_comments are integers

df_copy["score"] = df_copy["score"].astype(int)
df_copy["num_comments"] = df_copy["num_comments"].astype(int)

# Low quality — remove stories where score is less than 5

df_copy=(df_copy[df_copy["score"] >= 5]).copy()


# Whitespace — strip extra spaces from the title column

df_copy["title"] = df_copy["title"].str.strip()

# Rows after cleaning

print(f"Rows after cleaning : {len(df_copy)}")

# Step - 3 — Save as CSV
#------------------------------

# Save the cleaned DataFrame to data/trends_clean.csv
df_copy.to_csv("data/trends_clean.csv",index=False)


# Print a confirmation message with the number of rows saved

print(f"{len(df_copy)} records saved successfully!")

# Also print a quick summary: how many stories per category

print(f"Summary:")
print(df_copy["category"].value_counts())
