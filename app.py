import streamlit as st #rename streamlit reference to st

option = st.selectbox(
    "Choose your grade:",
    ["A", "B", "C", "Expulsion"]
)
if option != "Expulsion":
    st.write("Your grade is ", option)
else: st.write("Out.")
