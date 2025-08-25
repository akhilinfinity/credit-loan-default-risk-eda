import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#st.set_option('deprecation.showPyplotGlobalUse', False)  # to suppress warnings

@st.cache_data
def load_data():
    df = pd.read_csv('Loan_Default.csv')  # adjust file path
    return df

df = load_data()
st.title("Credit Loan Default Risk EDA")
st.write("Dataset preview:")
st.write(df.head())

st.subheader("Data Summary")
st.write(df.describe())

st.subheader("Missing Values")
st.write(df.isnull().sum())

st.subheader("Countplot for Categorical Features")

cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
selected_cat = st.selectbox("Select categorical column", cat_cols)

target = 'Status'  # your target variable

fig, ax = plt.subplots()
sns.countplot(x=selected_cat, hue=target, data=df, ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Boxplot for Numerical Features")

num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
selected_num = st.selectbox("Select numerical column", num_cols)

fig, ax = plt.subplots()
sns.boxplot(x=target, y=selected_num, data=df, ax=ax)
st.pyplot(fig)

st.subheader("Correlation Heatmap")

import numpy as np
corr = df[num_cols].corr()

fig, ax = plt.subplots(figsize=(10,8))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
st.pyplot(fig)

st.subheader("Filter Data")

region_filter = st.multiselect("Select Region", options=df['Region'].unique(), default=df['Region'].unique())

filtered_df = df[df['Region'].isin(region_filter)]
st.write(f"Filtered data: {filtered_df.shape[0]} records")
st.dataframe(filtered_df)

csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(label="Download filtered data as CSV", data=csv, file_name='filtered_data.csv', mime='text/csv')
