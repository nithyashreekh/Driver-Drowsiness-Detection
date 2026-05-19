import streamlit as st
import subprocess

st.title("🚗 Driver Drowsiness Detection")

st.write("Click the button below to start detection")

if st.button("Start Detection"):
    st.write("Starting camera...")
    subprocess.run(["py", "-3.10", "drowsinessdetection.py"])