import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")
st.write("Hello Sanisha")
st.text("Let's start")

name = st.text_input("Enter name:")
if st.button("Greet"):
    st.success(f"Hello,{name}!")

df = pd.DataFrame(np.random.randn(10, 2), columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

st.sidebar.title("Navigation")

st.video("https://youtu.be/OuoMJMWM-9o?si=-MKAHhpFCrJiJWMW")

upload_file = st.file_uploader("Upload a CSV", type='csv')
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)
    st.header("this is header")
    st.subheader("this is subheader")
    
    st.markdown()
    
st.text_input("naam batade plz..!")
st.text_area("likh de bhai kuch...")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("select a song",["pal pal","wishesh","haseen"])
st.multiselect("choose artist",["talwinder","kishor","chardiwari"])
st.radio("pick one",["option a","option b"])
st.checkbox("i agree to this terms")


if st.checkbox("show details"):
    st.info("more details to go")

option=st.radio("choose view",["show chart","show table"])

if option=="show chart":
    st.write("chart would apper here")
else:
    st.write("table would appear here")
    
with st.form("login_form"):
    username=st.text_input("username")
    password=st.text_input("password",type="password")
    submitted=st.form_submit_button("login")
    
if submitted:
    st.success(f"welcome,{username}!")
    