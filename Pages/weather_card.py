import streamlit as st
import requests
import os 
import base64
import html
from pathlib import Path
from dotenv import load_dotenv
from library import convert_date, color_pallete, icon_url, hourly_forecast_display, _svg, stat_html
import datetime as dt



load_dotenv()

KEY = os.getenv('WEATHER_API_KEY')
CITY = st.query_params.get('current_city')
COUNTRY = st.query_params.get('current_country')
DATE = st.query_params.get('current_date')
    
forecast = requests.get(f'http://api.weatherapi.com/v1/forecast.json', params = {'key' : KEY, 'q' : f'{CITY}, {COUNTRY}', 'days' : 5, 'aqi' : 'no', 'alerts' : 'no'}, timeout = 10).json()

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



ICON_HUMIDITY = _svg('<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>')
ICON_WIND = _svg('<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/>')
ICON_RAIN = _svg('<path d="M4 14.9A7 7 0 1 1 15.7 8h1.8a4.5 4.5 0 0 1 2.5 8.2"/><path d="M16 14v6"/><path d="M8 14v6"/><path d="M12 16v6"/>')
ICON_SUNSET = _svg('<path d="M12 10V2"/><path d="m4.9 10.9 1.4 1.4"/><path d="M2 18h2"/><path d="M20 18h2"/><path d="m19.1 10.9-1.4 1.4"/><path d="M22 22H2"/><path d="m16 6-4 4-4-4"/><path d="M16 18a4 4 0 0 0-8 0"/>')
ICON_SUNRISE = _svg('<path d="M12 2v8"/><path d="m4.9 10.9 1.4 1.4"/><path d="M2 18h2"/><path d="M20 18h2"/><path d="m19.1 10.9-1.4 1.4"/><path d="M22 22H2"/><path d="m8 6 4-4 4 4"/><path d="M16 18a4 4 0 0 0-8 0"/>')



def main():
    configuration_card()

    with st.container(key = 'back'):
        if st.button('← Back'):
            st.switch_page('app.py')

    city_display = html.escape(CITY.replace('+', ' '))

    if daytime == 1:
        sun_stat = stat_html(ICON_SUNSET, 'Sunset', sunset_time)
    else:
        sun_stat = stat_html(ICON_SUNRISE, 'Sunrise', sunrise_time)

    hero_html = (
        '<div class="wx-top">'
            '<div class="wx-place">'
                f'<div class="wx-city">{city_display}</div>'
                f'<div class="wx-country">{html.escape(COUNTRY)}</div>'
            '</div>'
            '<div class="wx-when">'
                f'<div class="wx-date">{date}</div>'
                f'<div class="wx-time">{hour}</div>'
            '</div>'
        '</div>'
        '<div class="wx-main">'
            '<div class="wx-now">'
                f'<img class="wx-now-icon" src="{weather_icon}" alt="Weather icon">'
                '<div class="wx-now-copy">'
                    f'<div class="wx-temp">{T_current}°C</div>'
                    f'<div class="wx-range"><span class="wx-hi">↑ {T_max}°C</span><span class="wx-lo">↓ {T_min}°C</span></div>'
                    f'<div class="wx-cond">{html.escape(state)}</div>'
                    f'<div class="wx-feels">Feels like {T_feel}°C</div>'
                '</div>'
            '</div>'
            '<div class="wx-stats">'
                + stat_html(ICON_HUMIDITY, 'Humidity', f'{humidity}%')
                + stat_html(ICON_WIND, 'Wind', f'{wind_speed} km/h')
                + stat_html(ICON_RAIN, 'Chance of rain', f'{rain_chance}%')
                + sun_stat +
            '</div>'
        '</div>'
    )

    with st.container(key = 'hero'):
        st.markdown(hero_html, unsafe_allow_html = True)

        #Hourly
        with st.container(key = 'hourly'):
            colunas = st.columns(5)
            hourly_forecast_display(forecast, colunas)

    days_html = ''
    for i in range(5):
        day = forecast['forecast']['forecastday'][i]
        day_date = dt.datetime.strptime(day['date'], '%Y-%m-%d')
        days_html += (
            '<div class="wx-day">'
                f'<div class="wx-day-name">{day_date.strftime("%a")}</div>'
                f'<div class="wx-day-date">{day_date.strftime("%d %b")}</div>'
                f'<img class="wx-day-icon" src="{icon_url(day["day"]["condition"]["icon"])}" alt="Weather icon">'
                f'<div class="wx-day-avg">{day["day"]["avgtemp_c"]}°C</div>'
                f'<div class="wx-day-range"><span class="wx-hi">↑ {day["day"]["maxtemp_c"]}°</span>'
                f'<span class="wx-lo">↓ {day["day"]["mintemp_c"]}°</span></div>'
            '</div>'
        )

    forecast_html = (
        '<div class="wx-fc-head">'
            '<div class="wx-fc-title">5-Day Forecast ☀️</div>'
            f'<div class="wx-fc-city">{city_display}</div>'
        '</div>'
        f'<div class="wx-days">{days_html}</div>'
    )

    with st.container(key = 'forecast'):
        st.markdown(forecast_html, unsafe_allow_html = True)



def configuration_card():
    st.set_page_config(
        page_title="Weather Application ☀️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    with open("weather.css", "r", encoding="utf-8") as file:
        css = file.read()

    # Same time-of-day background + frosted panel as the menu (app.py)
    current_hour = int(hour.split(':')[0])
    if 6 <= current_hour <= 11:
        background_name = 'morning_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(255,248,232,.10), rgba(255,243,209,.24))'
    elif 12 <= current_hour <= 18:
        background_name = 'day_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(243,247,255,.08), rgba(243,247,255,.20))'
    else:
        background_name = 'night_time.jpg'
        overlay = 'linear-gradient(180deg, rgba(5,15,35,.16), rgba(5,15,35,.28))'

    image_path = Path('Imagens') / background_name
    if not image_path.is_file():
        image_path = Path('static') / 'Imagens' / background_name

    if image_path.is_file():
        image_data = base64.b64encode(image_path.read_bytes()).decode('ascii')
        background_value = f'{overlay}, url("data:image/jpeg;base64,{image_data}")'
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


    st.markdown(f"<style>\n{css}\n{theme}\n</style>", unsafe_allow_html=True)




if __name__ == "__main__":
    main()