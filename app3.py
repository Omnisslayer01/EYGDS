import streamlit as st
number1=st.number_input("Enter the First Number: ")
number2=st.number_input("Enter the Second Number: ")
result=0

if st.button("Add"):
    result=number1+number2
    st.write("Result: ", result)
    
if st.button("Sub"):
    result=number1+number2
    st.write("Result: ", result)

if st.button("Mul"):
    result=number1*number2
    st.write("Result: ", result)

if st.button("Div"):
    result=number1/number2
    st.write("Result: ", result)