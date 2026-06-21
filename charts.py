# ==========================================
# Author : Saloni Tiwari
# Project : Anekantavada Analytics Framework
# File : charts.py
# Description : Visualizations
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

plt.style.use("ggplot")

df = pd.read_csv("data/elephant_perspectives.csv")

# Perspective Distribution

plt.figure(figsize=(8,5))
plt.bar(df["BodyPart"], [20]*len(df),
        color=["red","blue","green","orange","purple"])
plt.title("Perspective Distribution")
plt.ylabel("Truth Contribution (%)")
plt.savefig("charts/perspective_distribution.png")
plt.close()

# Variance Analysis

variance = df[["X","Y","Z"]].var()

plt.figure(figsize=(8,5))
variance.plot(kind="bar")
plt.title("Variance Analysis")
plt.savefig("charts/variance_analysis.png")
plt.close()

# Centroid Of Truth

model = KMeans(n_clusters=1,n_init=10)
model.fit(df[["X","Y","Z"]])

centroid = model.cluster_centers_[0]

plt.figure(figsize=(8,5))
plt.scatter(df["X"],df["Y"],s=200)
plt.scatter(
    centroid[0],
    centroid[1],
    s=500,
    marker="X",
    color="red"
)

plt.title("Centroid Of Truth")
plt.savefig("charts/centroid_of_truth.png")
plt.close()

# Sentiment Scores

sentiments = [0.4,0.1,0.0,0.2,-0.5]

plt.figure(figsize=(8,5))
plt.bar(df["Person"], sentiments)
plt.title("Sentiment Scores")
plt.savefig("charts/sentiment_scores.png")
plt.close()

# Cluster Analysis

plt.figure(figsize=(8,5))
plt.scatter(df["X"],df["Z"],s=200)
plt.title("Cluster Analysis")
plt.savefig("charts/cluster_analysis.png")
plt.close()

# Ensemble Learning Demo

plt.figure(figsize=(8,5))
plt.pie(
    [20,20,20,20,20],
    labels=df["Person"],
    autopct="%1.1f%%"
)
plt.title("Ensemble Learning Demo")
plt.savefig("charts/ensemble_learning_demo.png")
plt.close()

# Perspective Overlap

plt.figure(figsize=(8,5))
plt.plot(df["X"],label="X")
plt.plot(df["Y"],label="Y")
plt.plot(df["Z"],label="Z")
plt.legend()
plt.title("Perspective Overlap")
plt.savefig("charts/perspective_overlap.png")
plt.close()

# Truth Reconstruction

plt.figure(figsize=(8,5))
plt.scatter(df["X"],df["Y"],s=150)
plt.plot(df["X"],df["Y"])
plt.title("Truth Reconstruction")
plt.savefig("charts/truth_reconstruction.png")
plt.close()

# Feature Importance

plt.figure(figsize=(8,5))
plt.bar(
    ["X","Y","Z"],
    [0.34,0.33,0.33],
    color=["red","green","blue"]
)
plt.title("Feature Importance")
plt.savefig("charts/feature_importance.png")
plt.close()

# Dashboard Preview

plt.figure(figsize=(8,5))
plt.text(
    0.2,
    0.5,
    "Anekantavada Analytics Dashboard",
    fontsize=16
)
plt.axis("off")
plt.savefig("charts/anekantavada_dashboard.png")
plt.close()

print("\nAll Charts Generated Successfully")