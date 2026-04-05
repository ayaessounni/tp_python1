import streamlit as st
import pandas as pd
import numpy as np

# ===== TITLE =====
st.title("My First Streamlit App")

# ===== INPUT =====
name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=0, max_value=100)

# ===== BUTTON =====
if st.button("Submit"):
    st.write(f"Hello {name}, your age is {age}")

# ===== SELECT =====
movie = st.selectbox(
    "Choose your favorite movie:",
    ["Titanic", "Avatar", "Inception"]
)
st.write("You selected:", movie)

# ===== DATA TABLE =====
st.write("### Data Table")

data = pd.DataFrame({
    "Name": ["Ali", "Salah", "Ahmed"],
    "Age": [25, 30, 22]
})

st.write(data)

# ===== GRAPH =====
st.write("### Chart")

chart_data = pd.DataFrame(
    np.random.randn(10, 2),
    columns=["A", "B"]
)

st.line_chart(chart_data)