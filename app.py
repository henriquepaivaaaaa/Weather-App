import streamlit as st
import pandas as pd 



def main():

    configuration()

    st.header('Weather Application ☀️')


    with st.form("Search city"):
        
        city = st.text_input('Search City', placeholder = '🔍 Search for a city! Do not include hifens nor pontuation', label_visibility = 'collapsed')
       
        submitted = st.form_submit_button('Enter')

    
    if submitted and city.strip():
        try:
            if not city.isalpha():
                raise ValueError('The city name can only have letters')

            st.session_state['current_city'] = city

            st.switch_page('Pages/weather_card.py')

        except Exception as e:
            st.warning(f'{e}')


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
        </style>
    """, unsafe_allow_html=True)



if __name__ == "__main__":
    main()