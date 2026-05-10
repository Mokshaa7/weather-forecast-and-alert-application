import streamlit as st
from src.api_handler import fetch_weather_data
from src.weather_parser import parse_weather_data

st.title("Weather Forecast Dashboard")

city = st.text_input("Enter City")

if st.button("Get Weather"):

    data = fetch_weather_data(city)

    if data:
        parsed = parse_weather_data(data)

        st.write(parsed)