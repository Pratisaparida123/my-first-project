import streamlit as st
import joblib

# Load files
model = joblib.load("bike_model.pkl")
scaler = joblib.load("scaler.pkl")
feature_columns = joblib.load("feature_columns.pkl")

st.title("🚲 Bike Rental Demand Predictor")

st.success("Model loaded successfully!")

st.write("Expected Features:")
st.write(feature_columns)
import streamlit as st
import pandas as pd
import joblib

# Load files
model = joblib.load("bike_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

st.title("🚲 Bike Rental Demand Predictor")

yr = st.number_input("Year", 2011, 2012, 2011)
mnth = st.slider("Month", 1, 12, 6)
hr = st.slider("Hour", 0, 23, 12)
weekday = st.slider("Weekday", 0, 6, 3)

temp = st.slider("Temperature", 0.0, 1.0, 0.5)
hum = st.slider("Humidity", 0.0, 1.0, 0.5)
windspeed = st.slider("Windspeed", 0.0, 1.0, 0.2)

is_weekend = st.selectbox("Weekend", [0, 1])
quarter = st.selectbox("Quarter", [1, 2, 3, 4])

is_summer = st.selectbox("Is Summer", [0, 1])
is_winter = st.selectbox("Is Winter", [0, 1])

season_springer = st.selectbox("Season Springer", [0, 1])
season_summer = st.selectbox("Season Summer", [0, 1])
season_winter = st.selectbox("Season Winter", [0, 1])

holiday_Yes = st.selectbox("Holiday", [0, 1])
workingday_Working_Day = st.selectbox("Working Day", [0, 1])

weathersit_Heavy_Rain = st.selectbox("Heavy Rain", [0, 1])
weathersit_Light_Snow = st.selectbox("Light Snow", [0, 1])
weathersit_Mist = st.selectbox("Mist", [0, 1])

if st.button("Predict Bike Demand"):

    data = pd.DataFrame([[

        yr, mnth, hr, weekday,
        temp, hum, windspeed,
        is_weekend, quarter,
        is_summer, is_winter,
        season_springer,
        season_summer,
        season_winter,
        holiday_Yes,
        workingday_Working_Day,
        weathersit_Heavy_Rain,
        weathersit_Light_Snow,
        weathersit_Mist

    ]], columns=feature_columns)

    prediction = model.predict(data)

    st.success(f"Predicted Bike Demand: {prediction[0]:.0f}")
