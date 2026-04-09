import numpy as np
import pandas as pd

# Step - 1 — Load and Explore
# ---------------------------

# Load data/trends_clean.csv into a Pandas DataFrame

trend_df=pd.read_csv("data/trends_clean.csv")

# Print the first 5 rows

print(f"First 5 rows in the dataframe:\n{trend_df.head()}")

# Print the shape of the DataFrame (rows and columns)

print(f"\nShape of the DataFrame: {trend_df.shape}")

# Print the average score and average num_comments across all stories

print(f"\nAverage score : {trend_df["score"].mean()}")
print(f"\nAverage num_comments : {trend_df["num_comments"].mean()}")

# Step - 2 — Basic Analysis with NumPy
# ------------------------------------
# Use NumPy to answer these questions and print the results:
print("\nBasic Analysis using Numpy")

# 1.What is the mean, median, and standard deviation of score?

print(f"Score - Mean : {np.mean(trend_df["score"])}")
print(f"Score - Median : {np.median(trend_df["score"])}")
print(f"Score - Standard Deviation : {np.std(trend_df["score"])}")

# 2.What is the highest score and lowest score?

print(f"\nHighest score : {np.max(trend_df["score"])}")
print(f"Lowest score : {np.min(trend_df["score"])}")

# 3.Which category has the most stories?

more_stories = trend_df["category"].value_counts().idxmax()
print(f"\nCategory having the most stories : {more_stories}")

# 4.Which story has the most comments? Print its title and comment count.

more_comments = trend_df.sort_values("num_comments",ascending=False)
top_story = more_comments.iloc[0]
print(f"\nTitle : {top_story['title']} , Comment count : {top_story['num_comments']}")

# Step - 3 — Add New Columns
# --------------------------
# Column	    Formula
# engagement	num_comments / (score + 1) — how much discussion a story gets per upvote
# is_popular	True if score > average score, else False

trend_df["engagement"] = trend_df["num_comments"] / (trend_df["score"] + 1)
trend_df["is_popular"] =  trend_df["score"] > np.mean(trend_df["score"])

# Step - 4 — Save the Result
# --------------------------

# Save the updated DataFrame (with the 2 new columns) to data/trends_analysed.csv
trend_df.to_csv("data/trends_analysed.csv",index=False)

# Print a confirmation message
print(f"\n{len(trend_df)} records saved successfully with updated columns!")