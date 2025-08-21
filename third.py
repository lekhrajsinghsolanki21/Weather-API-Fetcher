

import requests

api_key = "bb7d448fc0b92db157b86de55ba250a6"

# User se city name input lena
city = input("Enter city name: ")

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)
data = response.json()

if response.status_code == 200 and "main" in data:
    print(f"\nWeather in {city}: {data['weather'][0]['description']}")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Humidity: {data['main']['humidity']}%")
else:
    print("City not found or API request failed!")
