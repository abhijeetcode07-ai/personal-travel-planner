import requests
from datetime import datetime
import random

def travel_planner():
    name = input("Enter the name of the country you are planning to visit : ").lower()
    
    try:
        country_info = requests.get(f"https://restcountries.com/v3.1/name/{name}")
        data_1 = country_info.json()

        if isinstance(data_1, dict) and "status" in data_1:
            print(f"Country not found! Please enter a valid country name.")
            return

        coordinates = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={data_1[0]['capital'][0]}&count=1")
        data_2 = coordinates.json()

        if "results" not in data_2:
            print("Could not fetch weather for this country.")
            return

        weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={data_2['results'][0]['latitude']}&longitude={data_2['results'][0]['longitude']}&current_weather=true")
        data_3 = weather.json()

        currency = requests.get(f"https://api.frankfurter.app/latest?from=INR&to={list(data_1[0]['currencies'].keys())[0]}")
        data_4 = currency.json()

    except requests.HTTPError:
        print("Url servers are not working!, Please try later.")
        return

    except Exception as e:
        print(e)
        return

    today = datetime.now()

    print(f"""
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        TRAVEL PLANNER - {datetime.strftime(today, ("%d %B %Y, %H:%M"))}
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
""")
    print("COUNTRY INFO")
    print(f"Capital : {data_1[0]['capital'][0]}")
    print(f"Region : {data_1[0]['region']}")
    print(f"Population : {data_1[0]['population'] :,}")
    print(f"Language : {list(data_1[0]['languages'].values())[0]}")
    print(f"Currency : {list(data_1[0]['currencies'].values())[0]['name']}\n\n")

    print(f"WEATHER AT {data_1[0]['capital'][0].upper()}")
    print(f"Temperature : {data_3['current_weather']['temperature']}°C")
    print(f"Windspeed : {data_3['current_weather']['windspeed']} km/h\n\n")

    print(f"CURRENCY")
    if "rates" in data_4:
        print(f"1 {data_4['base']} = {list(data_4['rates'].values())[0]} {list(data_1[0]['currencies'].keys())[0]}")
        print(f"10,000 {data_4['base']} = {round(10000*(list(data_4['rates'].values())[0]), 2) :,} {list(data_1[0]['currencies'].keys())[0]}\n\n")
    else:
        print("Currency conversion not available for this country.\n\n")

    activities = [
        "Exploring Local Markets: Visit vibrant wet markets or artisan street markets to experience daily life, see unique produce, and buy local handicrafts.",
        "Tasting Street Food: Sampling street food offers an authentic, affordable taste of local culture.",
        "Visiting Historical Sites/Museums: Explore landmarks, ancient ruins, museums, or cathedrals to understand the country's history.",
        "City Walking Tours: Walking tours provide a structured, in-depth look at a city's best architecture, neighborhoods, and secrets.",
        "Taking a Cooking Class: Learn to cook traditional dishes to take home a tangible piece of the local culture.",
        "Outdoor Activities (Hiking): Hiking in nature reserves, city parks, or mountains is a universal way to enjoy the landscape.",
        "Photography and Sightseeing: Capturing memorable photos of scenery, architecture, and daily life is a staple activity.",
        "Experiencing Local Festivals: Engaging in local festivals, parades, or ceremonies allows tourists to witness local customs firsthand.",
        "Visiting Cafes and Local Restaurants: Spending time in local cafes allows for people-watching and immersing oneself in the rhythm of the city.",
        "Using Public Transportation: Riding local buses, subways, or trams offers a unique, cost-effective view of how locals navigate their city."
    ]

    print("5-DAY ITINERARY")
    selected = random.sample(activities, k=5)
    for i in range(5):
        print(f"Day {i+1} : {selected[i]}\n")

    print(f"\n+{'~'*60}+")
    print("Have a great trip!")
    print(f"+{'~'*60}+")

travel_planner()
