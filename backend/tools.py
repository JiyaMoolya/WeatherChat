"""
Weather tool for LangChain agent.
Fetches weather data from OpenWeatherMap API.
"""
import os
import requests
from langchain.tools import tool


@tool
def get_weather(city: str) -> str:
    """
    Get current weather information for a given city.
    
    Args:
        city: Name of the city (e.g., "Pune", "Mumbai")
    
    Returns:
        String containing weather information or error message
    """
    data = get_weather_data(city)
    
    if "error" in data:
        return f"Error: {data['error']}"
        
    # Extract relevant weather information
    city_name = data.get("name", city)
    country = data.get("sys", {}).get("country", "")
    temp = data.get("main", {}).get("temp", "N/A")
    feels_like = data.get("main", {}).get("feels_like", "N/A")
    humidity = data.get("main", {}).get("humidity", "N/A")
    description = data.get("weather", [{}])[0].get("description", "N/A")
    wind_speed = data.get("wind", {}).get("speed", "N/A")
    
    # Format the response
    weather_info = f"""Current weather in {city_name}, {country}:
- Temperature: {temp}°C (feels like {feels_like}°C)
- Condition: {description.capitalize()}
- Humidity: {humidity}%
- Wind Speed: {wind_speed} m/s"""
    
    return weather_info


def get_weather_data(city: str) -> dict:
    """
    Fetch raw weather data (JSON) for a city.
    Used by the API endpoint for the dashboard.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    
    if not api_key:
        return {"error": "OpenWeatherMap API key not configured"}
    
    try:
        # OpenWeatherMap API endpoint
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
        
    except Exception as e:
        return {"error": str(e)}


def get_forecast_data(city: str) -> dict:
    """
    Fetch 5-day forecast data (JSON) for a city.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    
    if not api_key:
        return {"error": "OpenWeatherMap API key not configured"}
    
    try:
        # OpenWeatherMap 5-day Forecast API
        url = f"http://api.openweathermap.org/data/2.5/forecast"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
        
    except Exception as e:
        return {"error": str(e)}

