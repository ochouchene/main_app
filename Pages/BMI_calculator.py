#import module
import streamlit as st
import pandas as pd
import numpy as np

st.header("BMI Calculator")
st.write("Calculate your Body Mass Index (BMI) using this simple calculator.")
# Input fields for weight and height
weight = st.number_input("Enter your weight in kilograms (kg):")
radio_unit= st.radio("Select your height unit:", ("Centimeters","Meters","Feet"))

import streamlit as st

st.title("💪 BMI Calculator")

# Input: Weight
weight = st.number_input("Enter your weight in kilograms (kg):", min_value=0.0, key="weight_input")

# Input: Height unit (added unique key)
radio_unit = st.radio("Select your height unit:", ("Centimeters", "Meters", "Feet"), key="height_unit")

bmi = None  # Initialize BMI

# Height input depending on unit
if radio_unit == "Centimeters":
    height = st.number_input('Enter your height in Centimeters:', min_value=0.0, key="height_cm")
    if height > 0:
        bmi = weight / ((height / 100) ** 2)

elif radio_unit == "Meters":
    height = st.number_input('Enter your height in Meters:', min_value=0.0, key="height_m")
    if height > 0:
        bmi = weight / (height ** 2)

else:
    height = st.number_input('Enter your height in Feet:', min_value=0.0, key="height_ft")
    if height > 0:
        bmi = weight / ((height * 0.3048) ** 2)

# BMI result and category
if bmi is not None and bmi > 0:
    st.text(f"Your BMI Index is {bmi:.2f}")

    if bmi < 16:
        st.error("Extremely Underweight")
    elif bmi < 18.5:
        st.warning("Underweight")
    elif bmi < 25:
        st.success("Healthy")
    elif bmi < 30:
        st.warning("Overweight")
    else:
        st.error("Extremely Overweight")

else:
    st.warning("Please enter valid weight and height before calculating BMI.")