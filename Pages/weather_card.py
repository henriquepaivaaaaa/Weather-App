import streamlit as st
import pandas as pd 
import requests
import os 
from dotenv import load_dotenv
from library import convert_date, color_pallete, icon_url
import datetime as dt



load_dotenv()

KEY = os.getenv('WEATHER_API_KEY')
CITY = st.session_state.get('current_city')

if not CITY: 
    st.warning('Define a current city !')
    st.stop()

forecast = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={CITY}&days=5&aqi=no&alerts=no').json()

country = forecast['location']['country']

state = forecast['forecast']['forecastday'][0]['day']['condition']['text']
T_current = forecast['current']['temp_c']
T_feel = forecast['current']['feelslike_c']
T_max = forecast['forecast']['forecastday'][0]['day']['maxtemp_c']
T_min = forecast['forecast']['forecastday'][0]['day']['mintemp_c']
humidity = forecast['current']['humidity']
wind_speed = forecast['current']['wind_kph']
rain_chance = forecast['current']['chance_of_rain']
precipitation_mm = forecast['current']['precip_mm']
date = convert_date(dt.datetime.strptime(forecast['forecast']['forecastday'][0]['date'], '%Y-%m-%d'))
_, hour = forecast['location']['localtime'].split(" ")
weather_icon = icon_url(forecast['forecast']['forecastday'][0]['day']['condition']['icon'], 128)

daytime = forecast['current']['is_day']
sunrise_time = forecast['forecast']['forecastday'][0]['astro']['sunrise']
sunset_time = forecast['forecast']['forecastday'][0]['astro']['sunset']

background_color, card_color, secondary_color, primary_color ,accent_color, text_color, secondary_text_color, border_color, input_color, on_primary = color_pallete(hour)


def main():
    configuration_card()
    with st.container('weather-back-row'):
        if st.button('← Back'):
            st.switch_page('app.py')

    city_display = CITY.replace('+', ' ')
    with st.container(key = 'hero'):
        col1, col2, col3 = st.columns([2,2,1.5])
        with col1:
            st.markdown(f'## {CITY}')
            st.caption(f'{country}')
            st.image(weather_icon, width = 110)
        with col2:
            st.markdown(f'# {T_current}°C')
            st.caption(f'↑ {T_max}°C ↓ {T_min}°C')
            st.markdown(f'### {state}')
            st.caption(f'Feels like {T_feel}°C')

        with col3:
            st.markdown(f'**{date}**')
            st.markdown(f'**{hour}**')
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
                    st.caption('Humidity')
                    st.markdown(f'**{humidity}%**')
                    st.caption('Wind')
                    st.markdown(f'**{wind_speed}km/h**')
                    st.caption('Chance of rain')
                    st.markdown(f'**{rain_chance}%**')
                    if daytime == 1:
                        st.header('Sunset')
                        st.subheader(f'{sunset_time}')
                    else:
                        st.caption('Sunrise')
                        st.markdown(f'**{sunrise_time}**')

    with st.container():
        col = st.columns(5)
        for i in range(6):
            _,time_hour = forecast['forecast']['forecastday'][0]['hour'][i]['time'].split(' ')
            icon_hour = icon_url(forecast['forecast']['forecastday'][0]['hour'][i]['condition']['icon'])
            temp_hour = forecast['forecast']['forecastday'][0]['hour'][i]['temp_c']
            with col[0]:
                st.markdown(f'{time_hour}')
                st.image(icon_hour, width= 48)
                st.markdown(f'{temp_hour}°C')


    with st.container(key='forecast_head'):
        col1, col2 = st.columns([3,1])
        with col1:
            st.markdown('## 5-Day Forecast ☀️')
        with col2:
            st.markdown(f'**{CITY}**')

    with st.container():
        col = st.columns(5)
        for i in range(5):
            day_week = dt.datetime.strptime(forecast['forecast']['forecastday'][i]['date'], '%Y-%m-%d').strftime('%a')
            day_month = dt.datetime.strptime(forecast['forecast']['forecastday'][i]['date'], '%Y-%m-%d').strftime('%d %b')
            day_icon = icon_url(forecast['forecast']['forecastday'][i]['day']['condition']['icon'])
            day_temp_curr = forecast['forecast']['forecastday'][i]['day']['avgtemp_c']
            day_max_temp = forecast['forecast']['forecastday'][i]['day']['maxtemp_c']
            day_min_temp = forecast['forecast']['forecastday'][i]['day']['mintemp_c']

            with col[i]:
                st.markdown(f'### {day_week}')
                st.caption(f'{day_month}')
                st.image(day_icon, width=64)
                st.markdown(f'**{day_temp_curr}**')
                st.markdown(f'{f'↑ {day_max_temp}°C ↓ {day_min_temp}°C'}')



def configuration_card():
    st.set_page_config(
        page_title="Weather Application ☀️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    with open("weather.css", "r", encoding="utf-8") as file:
        css = file.read()

    theme = f"""
        :root {{
            --bg: {background_color};
            --card: {card_color};
            --secondary: {secondary_color};
            --primary: {primary_color};
            --accent: {accent_color};
            --text: {text_color};
            --text2: {secondary_text_color};
            --border: {border_color};
            --input: {input_color};
            --on-primary: {on_primary};
            --page-bg: {background_color};
            --panel-bg: {card_color};
            --panel-border: {border_color};
            --panel-shadow: 0 14px 38px rgba(15, 23, 42, .12);
        }}
    """


    st.markdown(f"<style>{theme}{css}</style>", unsafe_allow_html=True)




if __name__ == "__main__":
    main()