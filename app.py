import streamlit as st

st.title("Python Exam Test App")
name = st.text_input("Apna naam likho:")
if name:
    st.success(f"Hello {name}! Deployment successful.")
