import streamlit as st
import pandas as pd 
import requests
import os 
from dotenv import load_dotenv
from app import configuration, convert_date, color_pallete, icon_url
import datetime as dt

load_dotenv()
configuration()


KEY = os.getenv('WEATHER_API_KEY')
CITY = st.session_state['current_city']

forecast = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={CITY}&days=5&aqi=no&alerts=no').json()

country = forecast['location']['country']

state = forecast['forecast']['forecastday'][0]['condition']['text']
T_current = forecast['current']['temp_c']
T_feel = forecast['current']['feelslike_c']
T_max = forecast['forecast']['forecastday'][0]['day']['maxtemp_c']
T_min = forecast['forecast']['forecastday'][0]['day']['mintemp_c']
humidity = forecast['current']['humidity']
wind_speed = forecast['current']['wind_kph']
rain_chance = forecast['current']['chance_of_rain']
precipitation_mm = forecast['current']['precip_mm']
date = convert_date(dt.datetime.strptime(forecast['date'], '%Y-%m-%d'))
_, hour = forecast['location']['localtime'].split(" ")
weather_icon = forecast['forecast']['forecastday'][0]['condition']['icon']

daytime = forecast['current']['is_day']
sunrise_time = forecast['forecast']['forecastday'][0]['astro']['sunrise']
sunset_time = forecast['forecast']['forecastday'][0]['astro']['sunset']




def main():
    if st.button('← Back'):
        st.switch_page('app.py')

    
    with st.container():
        col1, col2, col3 = st.columns([2,2,1.5])
        with col1:
            st.header(f'{CITY}')
            st.subheader(f'{country}')
            st.markdown(weather_icon)
        with col2:
            st.header(f'{T_current}°C')
            st.subheader(f'↑{T_max}°C ↓{T_min}°C')
            st.subheader(f'{state}')
            st.markdown(f'Feels like {T_feel}°C')

        with col3:
            st.header(f'{date}')
            st.subheader(f'{hour}')
            with st.container():
                col1, col2 = st.columns([0.5,2.5])
                with col1:
                    st.markdown('💧')
                    st.markdown('💨')
                    st.markdown('☔')
                    if daytime == 1:
                        st.markdown('🌅')
                    else:
                        st.markdown('🌄')

                with col2:
                    st.header('Humidity')
                    st.subheader(f'{humidity}%')
                    st.header('Wind')
                    st.subheader(f'{wind_speed}km/h')
                    st.header('Chance of rain')
                    st.subheader(f'{rain_chance}')
                    if daytime == 1:
                        st.header('Sunset')
                        st.subheader(f'{sunset_time}')
                    else:
                        st.header('Sunrise')
                        st.subheader(f'{sunrise_time}')

    with st.container():
        col = st.columns(5)
        for i in range(6):
            _,time_hour = forecast['forecast']['forecastday'][0]['hour'][i]['time'].split(' ')
            icon_hour = forecast['forecast']['forecastday'][0]['hour'][i]['condition']['icon']
            temp_hour = forecast['forecast']['forecastday'][0]['hour'][i]['temp_c']
            with col[0]:
                st.markdown(f'{time_hour}')
                st.markdown(f'{icon_hour}')
                st.markdown(f'{temp_hour}°C')


    with st.container():
        col1, col2 = st.columns([3,1])
        with col1:
            st.header('5 Day Forecast ☀️')
        with col2:
            st.headr(f'{CITY}')

    with st.container():
        col = st.columns(5)
        for i in range(6):
            day_week = dt.datetime.strptime(forecast['forecast']['forecastday'][i]['date'], '%Y-%m-%d').strftime('%a')
            day_month = dt.datetime.strptime(forecast['forecast']['forecastday'][i]['date'], '%Y-%m-%d').strftime('%d %b')
            day_icon = icon_url(forecast['forecast']['forecastday'][i]['day']['condition']['icon'])
            day_temp_curr = forecast['forecast']['forecastday'][i]['day']['avgtemp_c']
            day_max_temp = forecast['forecast']['forecastday'][i]['day']['maxtemp_c']
            day_min_temp = forecast['forecast']['forecastday'][i]['day']['mintem_c']

            with col[i]:
                st.header(f'{day_week}')
                st.subheader(f'{day_month}')
                st.markdown(f'{day_icon}')
                st.markdown(f'{day_temp_curr}')
                st.markdown(f'{f'↑{day_max_temp}°C ↓{day_min_temp}°C'}')



if __name__ == "__main__":
    main()