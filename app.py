import streamlit as st
import pandas as pd 
import datetime as dt
import requests
import os 
from dotenv import load_dotenv
from pathlib import Path
import base64 
import regex as re
import pycountry
from library import color_pallete, icon_url, clock_display, validate_string, found_correct_location, country_flag


TODAY = dt.datetime.now()
COUNTRIES = []
for country in pycountry.countries:
    COUNTRIES.append(f'{country_flag(country.alpha_2)} {country.name}')

FAVORITE_COUNTRY = {'Paris' : 'France', 'New+York' : 'United States', 'Rome' : 'Italy', 'London' : 'United Kingdom', 'Tokyo': 'Japan'}
FAVORITE_CITY = ['Paris', 'New+York', 'Rome', 'London', 'Tokyo']
WEATHER = {
    'Sunny': [1000, 1003],
    'Cloudy': [1006, 1009, 1012, 1015, 1018, 1021, 1024, 1027, 1030, 1033, 1036, 1039, 1042, 1045, 1048, 1135, 1147],
    'Rainy': [1063, 1072, 1087, 1150, 1153, 1168, 1171, 1180, 1183, 1186, 1189, 1192, 1195, 1198, 1201, 1240, 1243, 1246, 1273, 1276],
    'Snowy': [1066, 1069, 1114, 1117, 1204, 1207, 1210, 1213, 1216, 1219, 1222, 1225, 1237, 1249, 1252, 1255, 1258, 1261, 1264, 1279, 1282]
}

load_dotenv()

KEY = os.getenv('WEATHER_API_KEY')

collumn = []

background_color, card_color, secondary_color, primary_color ,accent_color, text_color, secondary_text_color, border_color, input_color, on_primary = color_pallete(dt.datetime.now().strftime('%H:%M'))


def main():
    configuration()

    with st.container(key='app_header'):
        col1_cont1, col2_cont2 = st.columns([1.7,1], gap = 'medium', vertical_alignment='center')

        with col1_cont1:
            st.markdown('## Weather Application ☀️')
            
            date = st.date_input('Choose a date 🗓️',format = 'YYYY-MM-DD', value = dt.date.today(), width = 180)

        clock_display(col2_cont2)             
        

    #st.session_state['date'] = date

    
    with st.form("Search city"):
        col1, col2 = st.columns([5,1], gap = 'small', vertical_alignment='center')

        with col1:
            city = st.text_input('Search City', placeholder = '🔍 Search for a city ...', label_visibility = 'collapsed').strip()
          
        with col2:
            _,selected_country = st.selectbox('Select a country', options = COUNTRIES, accept_new_options= False).split(' ', 1)
            submitted = st.form_submit_button('🔍', shortcut = 'Enter', use_container_width = True)


   
    if selected_country and submitted:
        try:
            if not validate_string(city):
                st.warning('city name not valid')
                
            else:
                correct_location, warning = found_correct_location(KEY, city, selected_country)
            
                if correct_location:
                    st.switch_page('Pages/weather_card.py', query_params={'current_city' : city, 'current_country' : selected_country, 'current_date' : date})
                else:
                    st.warning(f'{warning}')
                
        except Exception as e:
            st.warning(f'{e}')
           
    
        

    st.divider()

    st.markdown(
        """<div class="popular-section-heading">
            <div class="popular-section-title">Popular Cities ⭐</div>
            <div class="popular-section-subtitle">Quickly check the current weather for some of the world's most visited cities.</div>
        </div>""",
        unsafe_allow_html=True
    )

    

    with st.container(key='popular_cities'):
        col = st.columns(5, gap='small')

        for i in range(5):
        
            weather_info = requests.get(f'http://api.weatherapi.com/v1/forecast.json', params = {'key' : KEY, 'q' : FAVORITE_CITY[i], 'days' : 1, 'aqi' : 'no', 'alerts' : 'no'}, timeout = 10).json()
        
            curr_temp = weather_info['current']['temp_c']
            max_temp = weather_info['forecast']['forecastday'][0]['day']['maxtemp_c']
            min_temp = weather_info['forecast']['forecastday'][0]['day']['mintemp_c']
            state = weather_info['current']['condition']['code']
            actual_state = weather_info['current']['condition']['text']
            icon = icon_url(weather_info['current']['condition']['icon'])
            daytime = weather_info['current']['is_day']
        
            
            with col[i]:
                with st.container(key=f'city_{i}'):
                    with st.container(key=f'photo_{i}'):
                        if daytime == 0:
                            st.image(f'Imagens/{FAVORITE_CITY[i]}_Night.jpg')
                        else:
                            if state in WEATHER['Sunny']:
                                st.image(f'Imagens/{FAVORITE_CITY[i]}_Sunny.jpg')
                    
                            elif state in WEATHER['Cloudy']:
                                st.image(f'Imagens/{FAVORITE_CITY[i]}_Cloudy.jpg')
                    
                            elif state in WEATHER['Rainy']:
                                st.image(f'Imagens/{FAVORITE_CITY[i]}_Rainy.jpg')
                    
                            else:
                                st.image(f'Imagens/{FAVORITE_CITY[i]}_Snowy.jpg')


                    with st.container(key = f'info_{i}'):
                        st.markdown(
                            f'''<div class="city-meta">
                                <div class="city-name">{FAVORITE_CITY[i].replace('+', ' ')}</div>
                                <div class="city-country">{FAVORITE_COUNTRY[FAVORITE_CITY[i]]}</div>
                            </div>''',
                            unsafe_allow_html=True
                        )


                    with st.container(key = f'current_{i}'):
                        st.markdown(
                            f'''<div class="city-current-row">
                                <img class="city-weather-icon" src="{icon}" alt="Weather icon">
                                <div class="city-weather-text">
                                    <div class="city-temperature">{curr_temp:.1f}°C</div>
                                    <div class="city-condition">{actual_state}</div>
                                </div>
                            </div>''',
                            unsafe_allow_html=True
                        )
                    with st.container(key = f'range_{i}'):
                        max_col, min_col = st.columns(2, gap = 'small')
                        with max_col:
                            st.markdown(f'<div class="city-high">↑ {max_temp:.1f}°C</div>', unsafe_allow_html=True)
                        with min_col:
                            st.markdown(f'<div class="city-low">↓ {min_temp:.1f}°C</div>', unsafe_allow_html=True)

def configuration():
    st.set_page_config(
        page_title='Weather Application ☀️',
        layout='wide',
        initial_sidebar_state='collapsed'
    )

    with open('weather.css', 'r', encoding='utf-8') as file:
        css = file.read()

    current_hour = dt.datetime.now().hour
    if 6 <= current_hour <= 11:
        background_name = 'morning_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(255,248,232,.10), rgba(255,243,209,.24))'
    elif 12 <= current_hour <= 18:
        background_name = 'day_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(243,247,255,.08), rgba(243,247,255,.20))'
    else:
        background_name = 'night_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(5,15,35,.16), rgba(5,15,35,.28))'

    # Background images can remain in Imagens/ or static/Imagens/.
    image_path = Path('Imagens') / background_name
    if not image_path.is_file():
        image_path = Path('static') / 'Imagens' / background_name

    if image_path.is_file():
        image_data = base64.b64encode(image_path.read_bytes()).decode('ascii')
        background_image = f'url("data:image/jpeg;base64,{image_data}")'
        background_value = f'{overlay}, {background_image}'
    else:
        background_value = background_color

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
        --page-bg: {background_value};
        --panel-bg: color-mix(in srgb, {card_color} 86%, transparent);
        --panel-border: color-mix(in srgb, {border_color} 78%, transparent);
        --panel-shadow: 0 16px 40px rgba(15, 23, 42, .16);
    }}
    """

    st.markdown(f'<style>\n{css}\n{theme}\n</style>', unsafe_allow_html=True)



if __name__ == "__main__":
    main()