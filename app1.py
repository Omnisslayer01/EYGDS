import streamlit as st
st.title("Some Basic Commands in streamlit")
name=st.text_input("Enter Your Name: ")

if st.button("submit"):
    st.write("hello",name)