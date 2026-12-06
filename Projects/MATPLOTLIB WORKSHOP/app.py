
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(page_title="Seaborn Dashboard", layout="wide")

st.title("Seaborn Data Visualization Dashboard")
st.write("Explore different visualizations using the Tips dataset.")

tips = pd.read_csv("tips_dataset.csv")

st.subheader("Dataset Preview")
st.dataframe(tips.head())

chart = st.selectbox(
    "Choose a visualization",
    ["Line Plot", "Bar Plot", "Box Plot", "Violin Plot",
     "Count Plot", "Scatter Plot", "Histogram"]
)

fig, ax = plt.subplots(figsize=(10, 5))

if chart == "Line Plot":
    sns.lineplot(data=tips, x="size", y="total_bill",
                 hue="sex", marker="o", ax=ax)

elif chart == "Bar Plot":
    sns.barplot(data=tips, x="day", y="total_bill",
                hue="sex", ax=ax)

elif chart == "Box Plot":
    sns.boxplot(data=tips, x="day", y="tip",
                hue="sex", ax=ax)

elif chart == "Violin Plot":
    sns.violinplot(data=tips, x="day", y="total_bill",
                   hue="sex", ax=ax)

elif chart == "Count Plot":
    sns.countplot(data=tips, x="day", hue="smoker", ax=ax)

elif chart == "Scatter Plot":
    sns.scatterplot(data=tips, x="total_bill", y="tip",
                    hue="sex", ax=ax)

elif chart == "Histogram":
    sns.histplot(data=tips, x="total_bill", bins=20,
                 kde=True, ax=ax)

st.pyplot(fig)
plt.close(fig)
