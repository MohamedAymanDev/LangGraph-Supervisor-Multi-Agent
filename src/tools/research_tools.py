import requests

from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get the current weather information for a city using Open-Meteo."""

    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1, "language": "en"},
            timeout=10
        )
        geo_response.raise_for_status()

        locations = geo_response.json().get("results", [])

        if not locations:
            return f"City '{city}' was not found."

        location = locations[0]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            },
            timeout=10
        )
        weather_response.raise_for_status()

        weather = weather_response.json()["current"]

        return (
            f"Weather in {location['name']}, {location.get('country', '')}:\n"
            f"Temperature: {weather['temperature_2m']}°C\n"
            f"Humidity: {weather['relative_humidity_2m']}%\n"
            f"Wind Speed: {weather['wind_speed_10m']} km/h"
        )

    except requests.RequestException as error:
        return f"Weather service error: {error}"


@tool
def search_wikipedia(query: str) -> str:
    """Search Wikipedia and return a summary about a topic."""

    try:
        response = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query",
                "list": "search",
                "srsearch": query,
                "format": "json",
                "srlimit": 1,
            },
            headers={"User-Agent": "LangGraphSupervisor/1.0"},
            timeout=10
        )
        response.raise_for_status()

        results = response.json()["query"]["search"]

        if not results:
            return f"No Wikipedia results found for '{query}'."

        title = results[0]["title"]

        summary_response = requests.get(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{requests.utils.quote(title)}",
            headers={"User-Agent": "LangGraphSupervisor/1.0"},
            timeout=10
        )
        summary_response.raise_for_status()

        summary = summary_response.json()

        return (
            f"Title: {title}\n"
            f"Summary: {summary.get('extract', 'No summary available.')}"
        )

    except requests.RequestException as error:
        return f"Wikipedia service error: {error}"