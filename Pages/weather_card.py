import streamlit as st
import pandas as pd 
import requests
import os 
from dotenv import load_dotenv
from app import configuration
import datetime as dt
from weather_card import convert_date

load_dotenv()
configuration()


KEY = os.getenv('WEATHER_API_KEY')
CITY = st.session_state['current_city']

forecast = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={CITY}&days=5&aqi=no&alerts=no').json()

T_current = forecast['current']['temp_c']
T_feel = forecast['current']['feelslike_c']
T_max = forecast['forecast']['forecastday']['day']['maxtemp_c']
T_min = forecast['forecast']['forecastday']['day']['mintemp_c']
humidity = forecast['current']['humidity']
wind_speed = forecast['current']['wind_kph']
rain_chance = forecast['current']['chance_of_rain']
precipitation_mm = forecast['current']['precip_mm']
date = convert_date(dt.datetime.strptime(forecast['Date'], '%Y-%m-%d'))
_, hour = forecast['location']['localtime'].split(" ")

def main():
    
    if st.button('⬅ Back'):
        st.switch_page('app.py')






if __name__ == "__main__":
    main()