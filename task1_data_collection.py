import requests                 # for API calls
import json                     # to get JSON string and to save file
import time                     # for delay
from datetime import datetime   # for getting current time
import os                       # to create folder

# API links
top_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
item_url = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# header (given in question)
headers = {"User-Agent": "TrendPulse/1.0"}

# categories and keywords
categories = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL, NBA, FIFA, sport, game, team, player, league, championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

# Step 1 — Make the API Calls 
response = requests.get(top_url, headers=headers)   # call API
ids = response.json()[:500]                         # take first 500 ids

# list to store final result
full_data = []

# count how many stories collected for each category
counts = {
    "technology": 0,
    "worldnews": 0,
    "sports": 0,
    "science": 0,
    "entertainment": 0
}

# to get current time
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


#Step 2 — Extract the Fields 
#---------------------------

# loop each category
for category in categories:

    print("Collecting", category)

    # loop each story id
    for id in ids:

        # stop if 25 reached
        if counts[category] >= 25:
            break

        try:
            # get story details
            r = requests.get(item_url.format(id), headers=headers)
            story = r.json()
        except:
            print("Error in fetching id", id)
            continue   # skip if error

        # if story empty, skip
        if story is None:
            continue

        # get title
        title = story.get("title", "")

        # convert to lowercase for matching
        title_lower = title.lower()

        # check keywords
        for word in categories[category]:

            if word in title_lower:

                # create dictionary
                story_dict = {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": now
                }

                # add to list
                full_data.append(story_dict)

                # increase count
                counts[category] = counts[category] + 1
                break   # stop checking more words

    # wait after each category
    time.sleep(2)

#Step 3 — Save to a JSON File
#-----------------------------

# create folder if not exists
if not os.path.exists("data"):
    os.makedirs("data")

# file name
file_name = "data/trends_" + datetime.now().strftime("%Y%m%d") + ".json"

# save file
with open(file_name, "w") as f:
    json.dump(full_data, f, indent=4)

# final print
print(f"Collected {len(full_data)} stories.Saved to {file_name}")
