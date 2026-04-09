import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1 — Setup
# ---------------
# Load data/trends_analysed.csv into a DataFrame

analysed_df = pd.read_csv("data/trends_analysed.csv")

# Create a folder called outputs/ if it doesn't exist
if not os.path.exists("outputs"):
    os.makedirs("outputs")


# Step 2 — Chart 1: Top 10 Stories by Score 
# ------------------------------------------

# Create a horizontal bar chart showing the top 10 stories by score

top_stories = analysed_df.sort_values("score",ascending=False).head(10)

# Use the story title on the y-axis (shorten titles longer than 50 characters)

short_title=[]

for title in top_stories["title"]:
    if len(title) > 50:
        short_title.append(title[:50]+"...")                # cropping title name from 0 to 50 only
    else:
        short_title.append(title)
top_stories["short_title"]= short_title

# Add a title and axis labels
sns.set_theme()
plt.figure(figsize=(10, 6))                                 # setting the canvas size to plot
plt.barh(top_stories["short_title"], top_stories["score"])  # using barh for horizontal bars
plt.title("Top 10 Stories per Category")                    # title
plt.xlabel("Score")                                         # x-axis label
plt.ylabel("Title")                                         # y-axis label
plt.gca().invert_yaxis()                                    # getting current axis and make it inverted to get top story at first
plt.tight_layout()                                          # avoid cropping of labels and overlapping

# Save as outputs/chart1_top_stories.png
plt.savefig("outputs/chart1_top_stories.png")                  # save chart
plt.show()                                                  # display chart


# Step 3 — Chart 2: Stories per Category
# ---------------------------------------

# Create a bar chart showing how many stories came from each category

category_count = analysed_df["category"].value_counts()

# Use a different colour for each bar
sns.set_theme()
plt.figure(figsize=(10,6))
plt.bar(category_count.index, category_count.values,
        color=["blue","green","orange","purple","red"],edgecolor="black")

# Add a title and axis labels


plt.title("Stories per category")
plt.xlabel("Category")
plt.ylabel("Story Count")
plt.tight_layout()

# Save as outputs/chart2_categories.png
plt.savefig("outputs/chart2_categories.png")   
plt.show()

# Step 4 — Chart 3: Score vs Comments
# ------------------------------------

# Create a scatter plot with score on the x-axis and num_comments on the y-axis

sns.set_theme()
plt.figure(figsize=(10,6))
sns.scatterplot(data=analysed_df,x="score",y="num_comments",hue="is_popular")

# Colour the dots differently for popular vs non-popular stories (use the is_popular column)


# Add a legend, title, and axis labels

plt.legend()
plt.title("Score vs Comments")
plt.xlabel("Scores")
plt.ylabel("Comments")
plt.tight_layout()

# Save as outputs/chart3_scatter.png
plt.savefig("outputs/chart3_scatter.png")
plt.show()


# Bonus — Dashboard
# -----------------
# Combine all 3 charts into one figure:

# Use plt.subplots(1, 3) or plt.subplots(2, 2) to lay them out together
fig,axes=plt.subplots(1,3,figsize=(18,6))               # fig → whole dashboard, axes → 3 charts

# -------- Chart 1: Top 10 Stories --------
top_stories = analysed_df.sort_values("score",ascending=False).head(10)

top_stories["short_title"]= top_stories["title"].str[:20] + "..."
axes[0].barh(top_stories["short_title"], top_stories["score"])      
axes[0].set_title("Top 10 Stories per Category")                    
axes[0].set_xlabel("Score")                                         
axes[0].set_ylabel("Title")                                         
axes[0].invert_yaxis() 


# -------- Chart 2: Stories per Category --------

category_count = analysed_df["category"].value_counts()

axes[1].bar(category_count.index, category_count.values,
        color=["blue","green","orange","purple","red"], edgecolor="black")

axes[1].set_title("Stories per category")
axes[1].tick_params(axis='x', rotation=30)              # caterogy labels diaplay angle

# -------- Chart 3: Scatter --------
sns.scatterplot(data=analysed_df,x="score",y="num_comments",hue="is_popular",ax=axes[2])

axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Scores")
axes[2].set_ylabel("Comments")


# Add an overall title: "TrendPulse Dashboard"
fig.suptitle("TrendPulse Dashboard", fontsize=16)       # suptitle → overall title for 3 charts
plt.tight_layout()

# Save as outputs/dashboard.png
plt.savefig("outputs/dashboard.png")
plt.show()