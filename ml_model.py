# ==========================================
# Author : Saloni Tiwari
# Project : Anekantavada Analytics Framework
# File : ml_model.py
# Description : KMeans Truth Discovery
# ==========================================

import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("data/elephant_perspectives.csv")

X = df[["X","Y","Z"]]

model = KMeans(
    n_clusters=1,
    random_state=42,
    n_init=10
)

model.fit(X)

centroid = model.cluster_centers_

print("\n========== ABSOLUTE TRUTH ==========\n")
print(centroid)

print("\nMachine Learning Completed")