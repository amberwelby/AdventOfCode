## Generic file distribution
## https://dariuslfuller.medium.com/creating-visuals-with-nltks-freqdist-ac4e667e49f3

# Revamp of my own https://github.com/amberwelby/FreqDist/blob/main/FreqDist.py

import seaborn
from matplotlib import pyplot as plt
import pandas as pd
from nltk import FreqDist

## Open file from user
localPath = "day1.txt"
paper = open(localPath, "r", encoding="utf8")
raw = paper.read()

punctuation = ["\n", ""] 
acceptedTokens = []

## Filter out unwanted tokens
for word in raw.split('\n'):
    if word not in punctuation:
        acceptedTokens.append(word)

## Get number of tokens to display from user
fdist = FreqDist(acceptedTokens)
print(fdist)
xWords = 3
mostCommon = 1
leastCommon = 1

## Display top x tokens
if (xWords > 0):
    common = fdist.most_common(xWords)
    print("Most common ")
    for word in common:
        print(word)
        mostCommon = mostCommon * int(word[0])

## Display bottom x tokens
if (xWords > 0):
    common = fdist.most_common()[-xWords:]
    print("Least common ")
    for word in common:
        print(word)
        leastCommon = leastCommon * int(word[0])

print(f"Product - most common: {mostCommon}")
print(f"Product - least common: {leastCommon}")
        
## Convert to Pandas series via Python dictionary
all_dist = pd.Series(dict(common))

## Set figure, variables
fig, ax = plt.subplots(figsize=(10,10))

## Seaborn plotting
plot = seaborn.barplot(x=all_dist.index, y=all_dist.values, ax=ax)
plt.xticks(rotation=30);
plt.show()

paper.close()