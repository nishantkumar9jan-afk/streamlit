import streamlit as st
x=st.radio('Are you a student',
           options=['Yes','No'])
if x=='Yes':
    st.write("Student")
else:
    st.write("Not Student")
st.title('Loan Approval App')
st.text_input("Name")
st.number_input("Enter Your Salary")
st.balloons()
st.button('check')
