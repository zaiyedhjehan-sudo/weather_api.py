import requests

API_KEY = "33e672cc1ae05bb94cd985adef5e93b6"

def get_weather(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            print("\nWeather Information")
            print("-------------------")
            print("City:", data["name"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Humidity:", data["main"]["humidity"], "%")
            print("Condition:", data["weather"][0]["description"])
        else:
            print("City not found!")

    except Exception as e:
        print("Error:", e)

city = input("Enter city name: ")
get_weather(city)