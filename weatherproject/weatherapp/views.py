from django.shortcuts import render
import requests
import datetime


def home(request):
    city = "Kasaragod"  
    weather = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city", "").strip()

       
        if not city:
            city = "Kasaragod"

    API_KEY = "c0ffb8e8647bd0676ac3b4e23bc86581"
    URL = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(URL, params=params, timeout=5)
        data = response.json()

        if response.status_code == 200:
            weather = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"].title(),
                "icon": data["weather"][0]["icon"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
            }
        else:
            error = f"Weather not found for '{city}'"

    except requests.exceptions.RequestException:
        error = "Weather service is unavailable. Try again later."

    context = {
        "weather": weather,
        "day": datetime.date.today(),
        "error": error
    }

    return render(request, "weatherapp/index.html", context)
