import requests
import streamlit as st
from dotenv import load_dotenv  #load_dotenv is a function in dotenv
import os

load_dotenv()

#API_KEY = "8c96c2a183f8b0e3ad10ab0f5a8c9978"  # Replace with your actual API key
API_KEY = os.getenv("WEATHER_API_KEY")  # Get the API key from environment variable

st.set_page_config(page_title="My Weather App", page_icon="❄️")
st.title("⛅Weather Forecast App")
st.write("Enter a city name and click on the button to get weather details.")
city = st.text_input('Enter the city name:')


API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


if(st.button('Get Weather')):
    response = requests.get(API_URL)

    if(response.status_code == 200):
        st.success("City found! ")

        data = response.json()
    
    #extract the weather data in variable
        Temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main'] # 0 is index of list weather
        #print(Temperature,humidity,wind_speed,weather)

        country = data['sys']['country']
        name = data['name']
        #used to put country name with city

        st.subheader(f"Weather details of {name}, {country}")
        #to print the city name and country name in subheader

        col1, col2= st.columns(2)
        col3, col4= st.columns(2)
        #creting 2 rows and 2 columns in each row by above line

        #col1, col2, col3, col4 = st.columns(4)
        #creating 4 columns by above line

        col1.metric('temperature', f"🌡️{Temperature} °C")
        col2.metric('humidity', f"💦{humidity} %")
        col3.metric('wind speed', f"🍃{wind_speed} m/s")
        col4.metric('weather', f"🌞{weather}")

        #st.metric('temperature', f"{Temperature} °C")
        #st.metric('humidity', f"{humidity} %")
        #st.metric('wind speed', f"{wind_speed} m/s")
        #st.metric('weather', f"{weather}")
        # --> its for vertical display of data 
    
    #to show warning if user does not enter city name and click on button
    elif(len(city) == 0):
       st.warning("Please enter a city name to get the weather details."  )



    else:
        st.error("City not found(Bhai thik se naam dal)")