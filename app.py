import streamlit as st
import pandas as pd 
import datetime as dt
import requests
import os 
from dotenv import load_dotenv
import regex as re


TODAY = dt.datetime.now()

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

def main():
    with st.container():
        configuration()
        col1_cont1, col2_cont2 = st.columns([4,2])

        with col1_cont1:
            st.header('Weather Application ☀️')
            

            date = st.date_input('Choose a date 🗓️',format = 'YYYY-MM-DD', value = dt.date.today(), width = 120)

        clock_display(col2_cont2)             
        

    #st.session_state['date'] = date

    
    with st.form("Search city"):
        col1, col2 = st.columns([4,1])

        with col1:
            city = st.text_input('Search City', placeholder = '🔍 Search for a city! Do not include hifens nor pontuation ! Dont add spaces in front or before the city name', label_visibility = 'collapsed')
        with col2:
            submitted = st.form_submit_button('🔍', shortcut = 'Enter')


   
    if submitted and city.strip():
        try:
            if not city.isalpha():
                raise ValueError('The city name can only have letters')

            st.session_state['current_city'] = city.replace(' ', '+')

            st.switch_page('Pages/weather_card.py')

        except Exception as e:
            st.warning(f'{e}')


    st.divider()

    st.header('Popular Cities ⭐')

    

    with st.container():
        col = st.columns(5)

        for i in range(5):
        
            weather_info = requests.get(f'http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={FAVORITE_CITY[i]}&days=1&aqi=no&alerts=no').json()
        
            curr_temp = weather_info['current']['temp_c']
            max_temp = weather_info['forecast']['forecastday'][0]['day']['maxtemp_c']
            min_temp = weather_info['forecast']['forecastday'][0]['day']['mintemp_c']
            state = weather_info['current']['condition']['code']
            actual_state = weather_info['current']['condition']['text']
            icon = icon_url(weather_info['current']['condition']['icon'])
            daytime = weather_info['current']['is_day']
        
            
            with col[i]:
                with st.container():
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
                
                    st.header(f'{FAVORITE_CITY[i]}')
                    st.subheader(f'{FAVORITE_COUNTRY[FAVORITE_CITY[i]]}')
                    st.write(actual_state)
                    st.image(f'{icon}')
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



def color_pallete(time: str):
    try:
        match = re.fullmatch(r'([01][0-9]|[2][0-3])\:([0-5][0-9])', time)
        if match:
            hour = match.group(1)
        else:
            raise ValueError('Incorrect time format')

        #Manhã
        if 6 <= int(hour) <= 11:
            background_color = '#FFF8E8'
            card_color = '#FFF3D1'
            secondary_color = '#FFE6A3' 
            primary_color = '#E5A12A' 
            accent_color = '#D48806'  
            text_color = '#1F2937'   
            secondary_text_color = '#6B7280'   
            border_color = '#F3E2B6'  
            input_color = '#FFFDF5'  
        
        #Tarde
        elif 12 <= int(hour) <= 18:
            background_color = '#F3F7FF' 
            card_color = '#EAF2FF'
            secondary_color = '#C9DCFF' 
            primary_color = '#477BFA'
            accent_color = '#2563EB' 
            text_color = '#1E3A8A'  
            secondary_text_color = '#64748B'  
            border_color = '#D7E3FF' 
            input_color = '#FFFFFF'
        
        #Noite
        else:
            background_color = '#0F172A'  
            card_color = '#1E293B'
            secondary_color = '#1E3A5F'  
            primary_color = '#8EAFFF'
            accent_color = '#60A5FA'
            text_color = '#E5E7EB' 
            secondary_text_color = '#94A3B8' 
            border_color = '#334155'
            input_color = '#0B1220' 

        
        return background_color, card_color, secondary_color, primary_color ,accent_color, text_color, secondary_text_color, border_color, input_color 


    except Exception as e:
        raise ValueError('Incorrect time')
    


def icon_url(icon, size = 64):
    if icon.startswith('//'):
        icon = 'https:' + icon

    return icon.replace('64x64', f'{size}x{size}')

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



def convert_date(date):
    try:
        complete_date = date.strftime('%a, %d %b %Y')

        return complete_date
    
    except Exception as e:
        raise ValueError('Incorrect date data type --- date needs to be a datetime object')



if __name__ == "__main__":
    main()