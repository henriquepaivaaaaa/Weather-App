import streamlit as st
import pandas as pd 
from app import configuration

configuration()

WEATHER = {'Sunny' :'☀️', 'Sunny with clouds': '⛅','Rainy' : '🌧️','Rainy thunderstorm' : '🌩️','Freezing cold' : '❄️','Snowing' : '🌨️','Foggy' : '🌫️'}


def main():
    
    if st.button('⬅ Back'):
        st.switch_page('app.py')




if __name__ == "__main__":
    main()