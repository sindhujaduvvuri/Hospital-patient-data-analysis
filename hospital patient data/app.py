import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Page configuration
st.set_page_config(page_title="Hospital Patient Data Analysis", layout="wide")

st.title("Hospital Patient Data Analysis Dashboard")

# ------------------ DEBUG SECTION ------------------
st.write("Current Directory:", os.getcwd())
st.write("Files in directory:", os.listdir())

# ------------------ LOAD DATA ------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("hospital_patient_data_150_rows.csv")
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

df = load_data()

if df is None:
    st.stop()

# ------------------ SIDEBAR FILTERS ------------------
st.sidebar.header("Filter Options")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

diagnosis_filter = st.sidebar.multiselect(
    "Select Diagnosis",
    options=df["Diagnosis"].unique(),
    default=df["Diagnosis"].unique()
)

filtered_df = df[
    (df["Gender"].isin(gender_filter)) &
    (df["Diagnosis"].isin(diagnosis_filter))
]

# ------------------ KPI SECTION ------------------
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Patients", len(filtered_df))
col2.metric("Average Age", round(filtered_df["Age"].mean(), 1))

if not filtered_df.empty:
    col3.metric("Most Common Diagnosis",
                filtered_df["Diagnosis"].mode().iloc[0])
    col4.metric("Most Common Admission Type",
                filtered_df["Admission_Type"].mode().iloc[0])
else:
    col3.metric("Most Common Diagnosis", "N/A")
    col4.metric("Most Common Admission Type", "N/A")

st.markdown("---")

# ------------------ CHARTS ------------------

# Age Distribution
st.subheader("Age Distribution")
fig1, ax1 = plt.subplots()
sns.histplot(filtered_df["Age"], bins=15, kde=True)
st.pyplot(fig1)

# Gender Distribution
st.subheader("Gender Distribution")
fig2, ax2 = plt.subplots()
filtered_df["Gender"].value_counts().plot(kind="bar", ax=ax2)
st.pyplot(fig2)

# Diagnosis Distribution
st.subheader("Diagnosis Distribution")
fig3, ax3 = plt.subplots()
filtered_df["Diagnosis"].value_counts().plot(kind="bar", ax=ax3)
st.pyplot(fig3)

# Admission Type Distribution
st.subheader("Admission Type Distribution")
fig4, ax4 = plt.subplots()
filtered_df["Admission_Type"].value_counts().plot(kind="bar", ax=ax4)
st.pyplot(fig4)

# Outcome Distribution
st.subheader("Outcome Distribution")
fig5, ax5 = plt.subplots()
filtered_df["Outcome"].value_counts().plot(kind="bar", ax=ax5)
st.pyplot(fig5)

st.markdown("---")

st.subheader("Raw Data Preview")
st.dataframe(filtered_df)