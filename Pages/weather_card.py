import streamlit as st
import pandas as pd 
import requests
import os 
from dotenv import load_dotenv
from app import configuration

load_dotenv()
configuration()

WEATHER = {'Sunny' :'☀️', 'Sunny with clouds': '⛅','Rainy' : '🌧️','Rainy thunderstorm' : '🌩️','Freezing cold' : '❄️','Snowing' : '🌨️','Foggy' : '🌫️'}

KEY = os.getenv('WEATHER_API_KEY')
CITY = st.session_state['current_city']
DATE = st.session_state['date']


current = requests.get(f'http://api.weatherapi.com/v1/current.json?key={KEY}&q={CITY}&aqi=no').json()

forecast = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={CITY}&days=5&aqi=no&alerts=no').json()

hourly = requests.get(f'http://api.weatherapi.com/v1/history.json?key={KEY}&q={CITY}&dt={DATE}').json()


def main():
    
    if st.button('⬅ Back'):
        st.switch_page('app.py')



if __name__ == "__main__":
    main()