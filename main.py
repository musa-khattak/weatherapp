import  requests#for fetching data from api
import json
import pyttsx3
while True:
    city = input("Enter the city name: ")
    try:
        #Replace 'YOUR_API_KEY' with your actual API key from weatherapi.com and don't remove the city f string .
        url = f"https://api.weatherapi.com/v1/current.json?key=YOUR_API_KEY&q={city}"
        r = requests.get(url)
        dic = json.loads(r.text)
        print(f"Temperature in {city} is {dic['current']['temp_c']}°C")
        pyttsx3.speak(f"Temperature in {city} is {dic['current']['temp_c']}°C")
    except Exception as e:
        print("Error occurred while fetching weather data.")