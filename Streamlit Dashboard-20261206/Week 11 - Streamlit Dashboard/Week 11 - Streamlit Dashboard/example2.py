
import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input, Button, slider usage")
name = st.text_input("Enter your name")

if st.button("Scan now"):
    st.write("Scanning...")

st.slider("slider", 10, 65, 25, 20)