import streamlit as st
import pandas as pd
st.title("Personel Details")

st.title("Enter your Word")
name = st.text_input("enter your name:")
if name:
    st.write(f"hello,{name}")
age = st.slider("choose your age")
if age:
    st.write(f"Your Age is,{age}")
df = pd.DataFrame({    "name":["mukesh","lali","adithya"],
    "age":[20,30,20]})
st.write(df)
files = st.file_uploader("upload your file here ",type="csv")
if files is not None:
    df = pd.read_csv(file)
    st.write(df)

options = ["cse","it","mech"]
choice = st.selectbox("choose your course", options)
if choice:
    st.write(f'your choice of course is{choice}')