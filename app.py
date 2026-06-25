
import streamlit as st
import joblib
import pandas as pd

model = joblib.load("bike_model.pkl")

st.title("Bike Rental Demand Predictor")

yr = st.number_input("Year (0=2011, 1=2012)", 0, 1)
mnth = st.number_input("Month", 1, 12)
hr = st.number_input("Hour", 0, 23)
weekday = st.number_input("Weekday", 0, 6)

temp = st.number_input("Temperature")
hum = st.number_input("Humidity")
windspeed = st.number_input("Windspeed")

if st.button("Predict"):

    data = pd.DataFrame([[yr, mnth, hr, weekday,
                          temp, hum, windspeed,
                          0, 1, 0, 0,
                          0, 1, 0,
                          0, 1,
                          0, 0, 0]],
                        columns=[
                            'yr','mnth','hr','weekday',
                            'temp','hum','windspeed',
                            'is_weekend','quarter',
                            'is_summer','is_winter',
                            'season_springer',
                            'season_summer',
                            'season_winter',
                            'holiday_Yes',
                            'workingday_Working Day',
                            'weathersit_Heavy Rain',
                            'weathersit_Light Snow',
                            'weathersit_Mist'
                        ])

    prediction = model.predict(data)

    st.success(f"Predicted Bike Rental Count: {prediction[0]:.0f}")
