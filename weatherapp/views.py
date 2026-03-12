from django.shortcuts import render
import requests

def home(request):

    data = {}
    error = None

    if request.method == "POST":

        city = request.POST.get("city")

        # Updated API Key
        api_key = "14bbde17d3f9e8a57addcf51a7b6aca0"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        weather = response.json()

        print(weather)   # debug output in terminal

        if weather.get("cod") == 200:

            data = {
                "city": city,
                "temperature": weather["main"]["temp"],
                "humidity": weather["main"]["humidity"],
                "wind": weather["wind"]["speed"],
                "description": weather["weather"][0]["description"]
            }

        else:
            error = "City not found. Please enter a valid city name."

    return render(request, "weather.html", {"data": data, "error": error})