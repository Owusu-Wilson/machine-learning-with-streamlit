import pandas as pd
import streamlit as st

data = pd.read_csv('data.csv')


st.title('Data columns:')
st.write(data.columns)

st.bar_chart(data=data, x='')