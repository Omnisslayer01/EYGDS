import streamlit as st

num1=st.number_input("Enter First Number: ")
num2=st.number_input("Enter Second number: ")
result=0
if st.button(" + "):
    result=num1+num2
    st.write(result)

operation=st.selectbox("Select the Opertion",["Add","Sub","Multi","Div"])

if st.button("Calculate"):
    if operation=="Add":
        result=num1+num2
        st.write(result)
    
    if operation=="Sub":
        result=num1-num2
        st.write(result)
    
    if operation=="Multi":
        result=num1*num2
        st.write(result)
    
    if operation=="Div":
        result=num1/num2
        st.write(result)

