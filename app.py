from helpers import *
import streamlit as st
st.title('Calculator of two numbers')
n1=int(st.number_input("enter 1st number:"))
n2=int(st.number_input("enter 2nd number:"))
st.write("select the option to do on the two numbers")
st.write("Type 1 - multiplication")
st.write("Type 2 - addition")
st.write("Type 3 - subtraction")
st.write("Type 4 - power")
st.write("Type 5 - divide")
st.write("Type 6 - floor division")

#operator=int(input("enter the option from the above:"))
operator=int(st.number_input("enter the option from the above:"))

if operator==1:
    st.write(multiply(n1,n2))
    
elif operator==2:
    st.write(add(n1,n2))
    
elif operator==3:
    st.write(sub(n1,n2))
    
elif operator==4:
    st.write(power(n1,n2))
    
elif operator==5:
    st.write(divide(n1,n2))
    
elif operator==6:
    st.write(floor(n1,n2))
    
else:
    st.write("please select valid option")