Task 2 - API Integration (Weather App) :

Objective :
Develop a Python application that fetches real-time weather information using a REST API. The application accepts user input, retrieves data from the OpenWeatherMap API, parses the JSON response, and displays the weather details.

Features :
- Fetches live weather information using an API
- Accepts city name as user input
- Parses JSON response
- Displays:
  - City Name
  - Temperature
  - Humidity
  - Weather Condition
- Handles invalid city names and network errors using exception handling

Technologies Used :
- Python 3
- Requests Library
- OpenWeatherMap API
- JSON

Requirements :
  Install the required Python library :
  Example :
  pip install requests
  
How to Run :
1. Open the project in Visual Studio Code.
2. Open the terminal.
3. Run the program:
python weather_api.py

4. Enter the city name when prompted.
Example:
Enter city name: Hyderabad

Sample Input :
Enter city name: Hyderabad
Sample Output :
Weather Information
-------------------
City: Hyderabad
Temperature: 31.5 °C
Humidity: 48 %
Condition: Clear Sky

API Used :
- OpenWeatherMap API -

Website:
https://openweathermap.org/api

JSON Response Example :

```json
{
  "name": "Hyderabad",
  "main": {
    "temp": 31.5,
    "humidity": 48
  },
  "weather": [
    {
      "description": "clear sky"
    }
  ]
}
```


Error Handling :
  The application handles:
- Invalid city names
- Internet connection issues
- API request failures

Example:
City not found!

Learning Outcomes :
  This project demonstrates:
- API Integration
- HTTP GET Requests
- JSON Parsing
- User Input Handling
- Exception Handling
- Working with External APIs

Author :
S.K. Zaiyedh Jehan

InternSpark's Intern
