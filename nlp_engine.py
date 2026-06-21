# ==========================================
# Author : Saloni Tiwari
# Project : Anekantavada Analytics Framework
# File : nlp_engine.py
# Description : Sentiment Analysis
# ==========================================

import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data/elephant_perspectives.csv")

scores = []

for text in df["Statement"]:
    polarity = TextBlob(text).sentiment.polarity
    scores.append(polarity)

df["Sentiment"] = scores

print("\n========== SENTIMENT SCORES ==========\n")
print(df[["Person","Statement","Sentiment"]])

df.to_csv(
    "data/elephant_sentiment.csv",
    index=False
)

print("\nSentiment File Saved")