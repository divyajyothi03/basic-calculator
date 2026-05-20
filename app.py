from helpers import *
import streamlit as st
st.title('Calculator of two numbers')
n1=int(st.number_input("enter 1st number:"))
n2=int(st.number_input("enter 2nd number:"))


operator=st.selectbox("Operator",['multiply','add','sub','power','divide','floor'])

if st.button("Show Results"):

 if operator=='multiply':
    st.write(multiply(n1,n2))
    
 elif operator=='add':
    st.write(add(n1,n2))
    
 elif operator=='sub':
    st.write(sub(n1,n2))
    
 elif operator=='power':
    st.write(power(n1,n2))
    
 elif operator=='division':
    st.write(divide(n1,n2))
    
 elif operator=='floor':
    st.write(floor(n1,n2))
    
 else:
    st.write("please select valid option")