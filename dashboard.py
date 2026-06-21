# ==========================================
# Author : Saloni Tiwari
# Project : Anekantavada Analytics Framework
# File : dashboard.py
# Description : Streamlit Dashboard
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------------
# Page Settings
# ------------------------------------------

st.set_page_config(
    page_title="Anekantavada Analytics Framework",
    layout="wide"
)

# ------------------------------------------
# Title
# ------------------------------------------

st.title("🧠 Anekantavada Analytics Framework")

# ------------------------------------------
# Introduction
# ------------------------------------------

st.header(
    "Reconstructing Truth Through Multiple Perspectives"
)

st.write(
    """
Inspired by the Jain philosophical principle of
Anekantavada (Many-Sided Reality), this framework
demonstrates how partial observations can be combined
to approach a broader truth.
"""
)

# ------------------------------------------
# Images Section
# ------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.image(
        "elephant.jpg",
        caption="The Elephant (Objective Reality)",
        use_container_width=True
    )

with col2:
    st.image(
        "blind_men_elephant.jpg",
        caption="The Blind Men and the Elephant",
        use_container_width=True
    )

# ------------------------------------------
# Story Explanation
# ------------------------------------------

st.markdown("""
## The Blind Men and the Elephant

Five blind observers touch different parts of the same elephant.

- Blind 1 touches the Leg → Pillar
- Blind 2 touches the Ear → Fan
- Blind 3 touches the Side → Wall
- Blind 4 touches the Tail → Broom
- Blind 5 touches the Trunk → Snake

Each observation is partially correct.

**Anekantavada teaches that truth emerges by combining multiple perspectives.**
""")

st.divider()

# ------------------------------------------
# Load Dataset
# ------------------------------------------

df = pd.read_csv(
    "data/elephant_perspectives.csv"
)

# ------------------------------------------
# Dataset
# ------------------------------------------

st.subheader("📋 Dataset")

st.dataframe(
    df,
    use_container_width=True
)

# ------------------------------------------
# Statistical Summary
# ------------------------------------------

st.subheader("📊 Statistical Summary")

st.dataframe(
    df[["X", "Y", "Z"]].describe(),
    use_container_width=True
)

# ------------------------------------------
# Collective Truth (Centroid)
# ------------------------------------------

centroid = df[
    ["X", "Y", "Z"]
].mean()

centroid_x = centroid["X"]
centroid_y = centroid["Y"]
centroid_z = centroid["Z"]

st.subheader("🎯 Collective Truth (Centroid)")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Mean X",
        round(centroid_x, 2)
    )

with col2:
    st.metric(
        "Mean Y",
        round(centroid_y, 2)
    )

with col3:
    st.metric(
        "Mean Z",
        round(centroid_z, 2)
    )

# ------------------------------------------
# Perspective Distribution
# ------------------------------------------

st.subheader("📈 Perspective Distribution")

fig = px.bar(
    df,
    x="Person",
    y="X",
    color="Perception",
    title="Perspective Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ------------------------------------------
# 3D Truth Explorer
# ------------------------------------------

st.subheader("🌍 3D Truth Explorer")

fig3d = px.scatter_3d(
    df,
    x="X",
    y="Y",
    z="Z",
    color="Perception",
    hover_name="Person",
    title="3D Representation of Perspectives"
)

fig3d.add_scatter3d(
    x=[centroid_x],
    y=[centroid_y],
    z=[centroid_z],
    mode="markers+text",
    text=["Truth"],
    textposition="top center",
    marker=dict(
        size=12,
        color="red",
        symbol="diamond"
    ),
    name="Truth Centroid"
)

fig3d.update_layout(
    scene=dict(
        xaxis_title="X Coordinate",
        yaxis_title="Y Coordinate",
        zaxis_title="Z Coordinate"
    )
)

st.plotly_chart(
    fig3d,
    use_container_width=True
)

# ------------------------------------------
# Truth Consensus Score
# ------------------------------------------

st.subheader("🎯 Truth Consensus Score")

df["ConsensusScore"] = (
    (
        (df["X"] - centroid_x) ** 2
        + (df["Y"] - centroid_y) ** 2
        + (df["Z"] - centroid_z) ** 2
    ) ** 0.5
)

st.dataframe(
    df[
        [
            "Person",
            "Perception",
            "ConsensusScore"
        ]
    ],
    use_container_width=True
)

# ------------------------------------------
# Consensus Ranking
# ------------------------------------------

st.subheader("🏆 Consensus Ranking")

fig_consensus = px.bar(
    df.sort_values(
        "ConsensusScore"
    ),
    x="Person",
    y="ConsensusScore",
    color="Perception",
    title="Distance From Collective Truth"
)

st.plotly_chart(
    fig_consensus,
    use_container_width=True
)

# ------------------------------------------
# Sentiment Analysis
# ------------------------------------------

st.subheader("😊 Sentiment Analysis")

sentiment_df = pd.read_csv(
    "data/elephant_sentiment.csv"
)

fig_sentiment = px.bar(
    sentiment_df,
    x="Person",
    y="SentimentScore",
    color="SentimentScore",
    title="Perspective Sentiment Scores"
)

st.plotly_chart(
    fig_sentiment,
    use_container_width=True
)

# ------------------------------------------
# SQL Query Explorer
# ------------------------------------------

st.subheader("🗄 SQL Query Explorer")

with open(
    "sql/anekantavada_queries.sql",
    "r",
    encoding="utf-8"
) as f:

    sql_code = f.read()

st.code(
    sql_code,
    language="sql"
)

# ------------------------------------------
# NLP Insights
# ------------------------------------------

st.subheader("📝 NLP Insights")

for _, row in sentiment_df.iterrows():

    if row["SentimentScore"] >= 0.7:

        st.success(
            f"{row['Person']} → Positive"
        )

    elif row["SentimentScore"] >= 0.5:

        st.info(
            f"{row['Person']} → Neutral"
        )

    else:

        st.error(
            f"{row['Person']} → Negative"
        )

# ------------------------------------------
# Conclusion
# ------------------------------------------

st.subheader("✅ Conclusion")

st.success(
    "Multiple perspectives combine to form a broader truth."
)