import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, Streamlit in Google Colab!")

name = st.text_input("What's your name?")
if name:
    st.write(f"Hello, {name}!")

number = st.slider("Select a number", 0, 100)
st.write(f"You selected: {number}")
