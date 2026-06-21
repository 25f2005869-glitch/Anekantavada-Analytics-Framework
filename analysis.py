# ==========================================
# Author : Saloni Tiwari
# Project : Anekantavada Analytics Framework
# File : analysis.py
# Description : Statistical Analysis
# ==========================================

import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------
# CSV File Path
# ------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "data" / "elephant_perspectives.csv"

print("\n========== FILE CHECK ==========\n")
print("Project Folder :", BASE_DIR)
print("CSV Path       :", CSV_FILE)
print("File Exists    :", CSV_FILE.exists())

if not CSV_FILE.exists():
    print("\nERROR : elephant_perspectives.csv not found!")
    exit()

# ------------------------------------------
# Load Dataset
# ------------------------------------------

df = pd.read_csv(CSV_FILE)

print("\n========== DATASET ==========\n")
print(df)

# ------------------------------------------
# Dataset Information
# ------------------------------------------

print("\n========== DATA TYPES ==========\n")
print(df.dtypes)

print("\n========== SHAPE ==========\n")
print("Rows :", df.shape[0])
print("Columns :", df.shape[1])

# ------------------------------------------
# Summary Statistics
# ------------------------------------------

print("\n========== SUMMARY STATISTICS ==========\n")
print(df.describe())

# ------------------------------------------
# Mean
# ------------------------------------------

print("\n========== MEAN ==========\n")
print(df[["X", "Y", "Z"]].mean())

# ------------------------------------------
# Median
# ------------------------------------------

print("\n========== MEDIAN ==========\n")
print(df[["X", "Y", "Z"]].median())

# ------------------------------------------
# Standard Deviation
# ------------------------------------------

print("\n========== STANDARD DEVIATION ==========\n")
print(df[["X", "Y", "Z"]].std())

# ------------------------------------------
# Variance
# ------------------------------------------

print("\n========== VARIANCE ==========\n")
print(df[["X", "Y", "Z"]].var())

# ------------------------------------------
# Correlation
# ------------------------------------------

print("\n========== CORRELATION MATRIX ==========\n")
print(df[["X", "Y", "Z"]].corr())

# ------------------------------------------
# Min Values
# ------------------------------------------

print("\n========== MIN VALUES ==========\n")
print(df[["X", "Y", "Z"]].min())

# ------------------------------------------
# Max Values
# ------------------------------------------

print("\n========== MAX VALUES ==========\n")
print(df[["X", "Y", "Z"]].max())

# ------------------------------------------
# Collective Truth (Centroid)
# ------------------------------------------

centroid = df[["X", "Y", "Z"]].mean()

print("\n========== COLLECTIVE TRUTH ==========\n")
print("Centroid Coordinates")
print(centroid)

# ------------------------------------------
# Perspective Diversity
# ------------------------------------------

variance_score = np.mean(df[["X", "Y", "Z"]].var())

print("\n========== PERSPECTIVE DIVERSITY ==========\n")
print("Average Variance :", round(variance_score, 2))

# ------------------------------------------
# Conclusion
# ------------------------------------------

print("\n========== CONCLUSION ==========\n")

print(
    "Different observers perceived different parts "
    "of the elephant. Statistical aggregation "
    "combines all partial truths into a collective truth."
)

print("\n========== ANALYSIS COMPLETED SUCCESSFULLY ==========\n")
import os

print("\n========== FILE CHECK ==========\n")

print("Current Folder :", os.getcwd())

print("\nData Folder Contents:")
print(os.listdir("data"))