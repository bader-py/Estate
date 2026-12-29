import streamlit as st
import pandas as pd
import numpy as np
import joblib
# تحميل الموديل
model = joblib.load("house_price_model.pkl")
st.title("House Price Prediction")
st.write("Enter the property details to predict its price.")
# إدخال البيانات
area = st.number_input(
   "Area (sq. ft.)",
   min_value=1,
   value=5000
)
bathrooms = st.number_input(
   "Number of Bathrooms",
   min_value=1,
   value=2
)
airconditioning = st.selectbox(
   "Air Conditioning",
   ["Yes", "No"]
)
stories = st.number_input(
   "Number of Stories",
   min_value=1,
   value=2
)
# التنبؤ
if st.button("Predict Price"):
   ac_value = 1 if airconditioning == "Yes" else 0
   new_house = pd.DataFrame([{
       "area": area,
       "bathrooms": bathrooms,
       "airconditioning": ac_value,
       "stories": stories
   }])
   prediction = np.expm1(model.predict(new_house))[0]
   st.success(f"Predicted House Price: {prediction:,.2f} SAR")

   # streamlit tun app.py