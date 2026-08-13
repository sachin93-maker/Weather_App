import requests
import streamlit as st

API_KEY = "83edbf5cfb9446e62f5ed08c6abd4da5"  # Replace with your actual API key


st.set_page_config(page_title="My Weather App", page_icon="❄️")
st.button('🌙')
st.title("☁ Weather Forecast App")
st.write("Enter a city name and click on the button to get weather details.")
city = st.text_input('Enter the city name:')

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


if(st.button('Get Weather')):
    response = requests.get(API_URL)
    if(response.status_code==200):
        st.success('Fetched Successfully')
        data = response.json()
    
    #extract the weather data in variable
        Temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main'] # 0 is index of list weather
        country=data['sys']['country']
        city=data['name']
        print(Temperature,humidity,wind_speed,weather)

        # create 4 columns
        st.subheader(f'weather for {city}, {country}')
        col1, col2= st.columns(2)
        col3, col4= st.columns(2)
        col1.metric('Temperature',f'🌡{Temperature}C')
        col2.metric('Humidity',f'💧{humidity}°')
        col3.metric('wind speed',f'💨{wind_speed}')
        col4.metric('Weather',f'⛅{weather}')

    elif(len(city)==0):
            st.warning("Enter valid name")

    else:
        st.error('city not found')