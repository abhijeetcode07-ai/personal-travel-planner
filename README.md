# Personal Travel Planner 🌍

A Python terminal app that acts as a smart travel planner combining three live APIs. Built as part of my **CS50P — Lecture 4: Libraries** project.

## What it does

Enter any country name and the program fetches real live data from three different APIs to give you a complete travel overview — country info, live weather at the capital, currency conversion from INR, and a randomly generated 5-day itinerary.

### Features:
- **Country Profile** — name, capital, region, population, language, currency
- **Live Weather** — current temperature and windspeed at the capital city
- **Live Currency Conversion** — real time INR conversion to local currency
- **5-Day Itinerary** — randomly generated unique daily activities
- **Full exception handling** — invalid countries, API failures, unsupported currencies

## Example Output

```
Enter the name of the country you are planning to visit : japan

+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        TRAVEL PLANNER - 09 May 2026, 21:35
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+

COUNTRY INFO
Capital    : Tokyo
Region     : Asia
Population : 125,700,000
Language   : Japanese
Currency   : Japanese Yen

WEATHER AT TOKYO
Temperature : 18.2°C
Windspeed   : 8.4 km/h

CURRENCY
1 INR = 0.0017 JPY
10,000 INR = 17.0 JPY

5-DAY ITINERARY
Day 1 : Visiting Historical Sites/Museums: Explore landmarks and ancient ruins...
Day 2 : Tasting Street Food: Sampling street food offers an authentic taste...
Day 3 : Photography and Sightseeing: Capturing memorable photos of scenery...
Day 4 : Taking a Cooking Class: Learn to cook traditional dishes...
Day 5 : City Walking Tours: Walking tours provide an in-depth look at the city...

+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
Have a great trip!
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
```

## APIs Used

| API | Purpose |
|---|---|
| restcountries.com | Country information |
| open-meteo.com | Live weather data |
| frankfurter.app | Live currency rates |

## How to run

Install the required library first:
```bash
pip install requests
```

Then run:
```bash
python travel_planner.py
```

## Concepts used

- `import requests` — fetching data from 3 live APIs → Lecture 4
- `response.json()` — converting API response to Python dictionary → Lecture 4
- `random.sample()` — unique activity selection → Lecture 2 + 4
- `datetime` — formatted date and time display → Lecture 4
- Exception handling — invalid countries, API failures → Lecture 3
- Dictionaries, lists, loops → Lecture 2
- `if/elif/else`, conditionals → Lecture 1
- f-strings, functions, `main()` convention → Lecture 0

---

*Built with Python 3 | CS50P Lecture 4*
