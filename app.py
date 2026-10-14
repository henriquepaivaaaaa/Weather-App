import streamlit as st
import pandas as pd 
import datetime as dt
import requests
import os 
from dotenv import load_dotenv


TODAY = dt.datetime.now()
MONTHS = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December"
}

FAVORITE = {'Paris' : 'France', 'New York' : 'United States', 'Rome' : 'Italy', 'London' : 'United Kingdom', 'Tokyo': 'Japan'}
WEATHER = {'Sunny' :'☀️', 'Sunny with clouds': '⛅','Rainy' : '🌧️','Rainy thunderstorm' : '🌩️','Freezing cold' : '❄️','Snowing' : '🌨️','Foggy' : '🌫️'}


load_dotenv()

KEY = os.getenv('WEATHER_API_KEY')

collumn = []

def main():
    with st.container():
        configuration()
        col1_cont1, col2_cont2 = st.columns([4,2])

        with col1_cont1:
            st.header('Weather Application ☀️')
            

            date = st.date_input('Choose a date 🗓️',format = 'YYYY-MM-DD', value = dt.date.today(), width = 120)

        clock_display(col2_cont2)             
        

    st.session_state['date'] = date

    
    with st.form("Search city"):
        col1, col2 = st.columns([4,1])

        with col1:
            city = st.text_input('Search City', placeholder = '🔍 Search for a city! Do not include hifens nor pontuation', label_visibility = 'collapsed')
        with col2:
            submitted = st.form_submit_button('🔍', shortcut = 'Enter')


   
    if submitted and city.strip():
        try:
            if not city.isalpha():
                raise ValueError('The city name can only have letters')

            st.session_state['current_city'] = city

            st.switch_page('Pages/weather_card.py')

        except Exception as e:
            st.warning(f'{e}')


    st.divider()

    st.header('Favorite Cities ⭐')

    for i in range(5):
        collumn.append(st.collumns(2))



    for i in range(5):
        weather_info = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={FAVORITE[i]}&days=1&aqi=no&alerts=no').json()
        
        curr_temp = weather_info['current']['temp_c']
        feel_temp = weather_info['current']['feelslike_c']
        max_temp = weather_info['forecast']['forecastday']['day']['maxtemp_c']
        min_temp = weather_info['forecast']['forecastday']['day']['mintemp_c']
        state = WEATHER[weather_info['current']['text']] 

        with collumn[i]:
            st.image()

            st.header(f'{FAVORITE[i]}')
            st.subheader(f'{FAVORITE[FAVORITE[i]]}')
            st.write(state)
            st.write(f'{curr_temp}°C')
            st.write(f'↑ {max_temp}°C')
            st.write(f'↓ {min_temp}°C')
            
    






def configuration():
    
    st.set_page_config(page_title = 'Weather Application ☀️', layout = 'centered', initial_sidebar_state = 'collapsed')

    st.markdown("""
        <style>
            [data-testid="stSidebar"] {
                display: none;
            }
    
            [data-testid="stSidebarNav"] {
                display: none;
            }
    
            [data-testid="collapsedControl"] {
                display: none;
            }

            [data-testid="stForm"]{
                
            }

            [data-testid="stTextInput"] input {
                height: 48px;
                min-height: 48px;
                box-sizing: border-box;
            }
            
            [data-testid = "stFormSubmitButton"] button {
                background-color: #477BFA;
                color: white;
                border: none;
                border-radius: 14px;
                padding: 0.65rem 1.5rem;
                font-size: 14px;
                height: 48px;
                margin = 0;
                border-sizing: border-box;
                font-weight: 600;
                min-height: 48px;
                box-shadow: 0 4px 10px rgba(71, 123, 250, 0.25);
                transition: all 0.2s ease;
            }

            [data-testid = "stFormSubmitButton"] button:hover{
                background-color: #5d89f5;
                color: white;
                box-shadow: 0 5px 12px rgba(71, 123, 250, 0.35);
            }

            .clock-card {
             background-color: #edf2ff;
             border-radius: 16px;
             padding: 12px 16px;
             display: flex;
             align-items: center;
             gap: 12px;
             color: #263653;
            }
                
            .clock-icon {
             font-size: 34px;
             line-height: 1;
            }
                
            .clock-time {
             font-size: 26px;
             font-weight: 700;
             line-height: 1.2;
            }
                
            .clock-date {
             font-size: 12px;
             color: #52627d;
             margin-top: 3px;
            }
        </style>
    """, unsafe_allow_html=True)

    


@st.fragment(run_every="60s")
def clock_display(column):
    with column:
        now = dt.datetime.now()

        st.markdown(f"""
            <div class="clock-card">
                <div class="clock-icon">🕒</div>
                <div>
                    <div class="clock-time">{now.strftime('%H:%M')}</div>
                    <div class="clock-date">
                        {now.strftime('%A, %d %b %Y')}
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()