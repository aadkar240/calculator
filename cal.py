import streamlit as st
st.title("calculator application")

num1=st.number_input("enter the first number",)

num2=st.number_input("enter the second number",)

operation=st.selectbox(
    "choose the operation",
    ("addition","multiplication","subtraction","division")
)

if st.button("calculate"):
    if operation == "addition":
        result=num1+num2
    elif operation == "multiplication":
        result=num1*num2
    elif operation == "subtraction":
        result=num1=num2
    elif operation == "division":
        if num2==0:
            st.error("invalid number inserted")
            result=None
            
        else:
            result=num1/num2
    if result is not None:
        st.success(f"result:{result}")                   
