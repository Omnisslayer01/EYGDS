import streamlit as st 
st.title("Some basic command like lider button etc")

age=st.slider("Enter Your AGe",0,100,25)
city=st.selectbox("Choose Your City",["Pune","Delhi","Mumbai","Kolkata"],)

if st.button("Show Details"):
    st.write("Age: ", age)
    st.write("City:  ", city)