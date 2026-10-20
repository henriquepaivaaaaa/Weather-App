import streamlit as st
import datetime as dt
import regex as re
import requests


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
            on_primary = '#1F2937'
        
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
            on_primary = '#FFFFFF'
        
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
            on_primary = '#0F172A'

        
        return background_color, card_color, secondary_color, primary_color ,accent_color, text_color, secondary_text_color, border_color, input_color, on_primary 


    except Exception as e:
        raise ValueError('Incorrect time')


def icon_url(icon, size = 64):
    if icon.startswith('//'):
        icon = 'https:' + icon

    return icon.replace('64x64', f'{size}x{size}')


def convert_date(date):
    try:
        complete_date = date.strftime('%a, %d %b %Y')

        return complete_date
    
    except Exception as e:
        raise ValueError('Incorrect date data type --- date needs to be a datetime object')


def validate_string(word: str):
    #checks if the string is composed of only letters from the alphabet and spaces
    try:
        i = len(word) - 1
        is_word = True
        letter_count = 0

        while i >= 0:
            if word[i].isalpha():
                i -= 1
                letter_count += 1
                continue
            elif word[i] == ' ':
                i -= 1
                continue
            else:
                is_word = False
                break

        if letter_count == 0:
            is_word = False
        
        return is_word
    
    except TypeError:
       raise TypeError('Incorrect format, a city name is composed of letters not numbers!')


def found_correct_location(KEY, city, country):
    try:
        location = requests.get(f'http://api.weatherapi.com/v1/forecast.json', params = {'key' : KEY, 'q' : city, 'aqi' : 'no'}, timeout = 10).json()
        if location.get('error', {}):
            return False, 'No matching location found.'

        else:
            cityy = location['location']['name']
            countryy = location['location']['country']
            location_country = requests.get(f'http://api.weatherapi.com/v1/forecast.json', params = {'key' : KEY, 'q' : f'{city}, {country}', 'aqi' : 'no'}, timeout = 10).json()
                        
            if location_country.get('location', {}).get('name') == cityy and location_country.get('location', {}).get('country') == countryy:
                return True, ''
            else:
                return False, 'No matching location found.'
            
    except requests.exceptions.ConnectionError:
        raise ValueError('No internet connection, please check your connection')

    
    except requests.exceptions.Timeout:
        raise ValueError('The request timedout, please try again')

    
    except requests.exceptions.RequestException as e:
        raise ValueError(f'Request failed: {e}')
    

def country_flag(code):
    return "".join(
        chr(ord(char) + 127397)
        for char in code.upper()
    )


def stat_html(icon, label, value):
    return (f'<div class="wx-stat"><span class="wx-stat-ico">{icon}</span>'
            f'<div><div class="wx-stat-label">{label}</div>'
            f'<div class="wx-stat-value">{value}</div></div></div>')


def _svg(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">' + paths + '</svg>')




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


@st.fragment(run_every = "60s")
def hourly_forecast_display(forecast, col):
    with st.container():
        #col = st.columns(5)
        _,hour = forecast['location']['localtime'].split(' ')
        local_hour = dt.datetime.strptime(hour, '%H:%M').strftime('%H')
        pos = int(local_hour) + 1
        j = 0
        i = 0
        while i < 5:
            if pos == len(forecast['forecast']['forecastday'][0]['hour']):
                pos = 0
                j = 1
            _,time_hour = forecast['forecast']['forecastday'][j]['hour'][pos]['time'].split(' ')
            icon_hour = icon_url(forecast['forecast']['forecastday'][j]['hour'][pos]['condition']['icon'])
            temp_hour = forecast['forecast']['forecastday'][j]['hour'][pos]['temp_c']
            with col[i]:
                st.markdown(f'{time_hour}')
                st.image(icon_hour, width= 48)
                st.markdown(f'{temp_hour}°C')

            pos += 1
            i += 1