import requests
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

# JSON storage paths for caching without database
HISTORY_FILE = 'search_history.json'
FAVORITES_FILE = 'favorites.json'
CACHE_FILE = 'weather_cache.json'

class JSONStorage:
    """Handle JSON-based storage for search history and favorites"""
    
    @staticmethod
    def ensure_file_exists(filename):
        if not os.path.exists(filename):
            with open(filename, 'w') as f:
                json.dump([], f)
    
    @staticmethod
    def load_data(filename):
        try:
            JSONStorage.ensure_file_exists(filename)
            with open(filename, 'r') as f:
                return json.load(f)
        except:
            return []
    
    @staticmethod
    def save_data(filename, data):
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

class WeatherCache:
    """Cache weather data to reduce API calls"""
    
    @staticmethod
    def get_cached(city):
        data = JSONStorage.load_data(CACHE_FILE)
        for item in data:
            if item['city'].lower() == city.lower():
                cached_time = datetime.fromisoformat(item['timestamp'])
                if datetime.now() - cached_time < timedelta(minutes=10):
                    return item['data']
        return None
    
    @staticmethod
    def set_cache(city, data):
        cache_data = JSONStorage.load_data(CACHE_FILE)
        # Remove old entry if exists
        cache_data = [item for item in cache_data if item['city'].lower() != city.lower()]
        cache_data.append({
            'city': city,
            'data': data,
            'timestamp': datetime.now().isoformat()
        })
        # Keep only last 50 cities
        if len(cache_data) > 50:
            cache_data = cache_data[-50:]
        JSONStorage.save_data(CACHE_FILE, cache_data)

class SearchHistory:
    """Manage search history without database"""
    
    @staticmethod
    def add(city):
        history = JSONStorage.load_data(HISTORY_FILE)
        entry = {
            'city': city,
            'timestamp': datetime.now().isoformat()
        }
        # Remove duplicate
        history = [h for h in history if h['city'].lower() != city.lower()]
        history.insert(0, entry)
        # Keep only last 20 searches
        history = history[:20]
        JSONStorage.save_data(HISTORY_FILE, history)
    
    @staticmethod
    def get_all():
        return JSONStorage.load_data(HISTORY_FILE)
    
    @staticmethod
    def clear():
        JSONStorage.save_data(HISTORY_FILE, [])

class Favorites:
    """Manage favorite cities without database"""
    
    @staticmethod
    def add(city):
        favorites = JSONStorage.load_data(FAVORITES_FILE)
        if city.lower() not in [f['city'].lower() for f in favorites]:
            favorites.append({'city': city, 'added_at': datetime.now().isoformat()})
            JSONStorage.save_data(FAVORITES_FILE, favorites)
            return True
        return False
    
    @staticmethod
    def remove(city):
        favorites = JSONStorage.load_data(FAVORITES_FILE)
        favorites = [f for f in favorites if f['city'].lower() != city.lower()]
        JSONStorage.save_data(FAVORITES_FILE, favorites)
    
    @staticmethod
    def get_all():
        return JSONStorage.load_data(FAVORITES_FILE)
    
    @staticmethod
    def is_favorite(city):
        favorites = JSONStorage.load_data(FAVORITES_FILE)
        return any(f['city'].lower() == city.lower() for f in favorites)

class WeatherAPI:
    """Advanced weather API client with multiple endpoints"""
    
    BASE_URL = "https://api.openweathermap.org/data/2.5"
    # Use environment variable or add your API key here
    API_KEY = os.getenv('OPENWEATHER_API_KEY', 'your_api_key_here')
    
    @staticmethod
    def _use_dummy_data() -> bool:
        return not WeatherAPI.API_KEY or 'your_api_key' in WeatherAPI.API_KEY.lower()

    @staticmethod
    def _dummy_current_weather(city: str, units: str = 'metric') -> Dict:
        now = int(datetime.now().timestamp())
        temp = 18.0 if units == 'metric' else 64.4
        return {
            'weather': [{'description': 'Clear sky', 'icon': '01d'}],
            'main': {
                'temp': temp,
                'feels_like': temp,
                'temp_min': temp - 2,
                'temp_max': temp + 2,
                'pressure': 1015,
                'humidity': 55,
            },
            'wind': {'speed': 4.5, 'gust': 6.0},
            'visibility': 10000,
            'clouds': {'all': 5},
            'coord': {'lat': 51.5074, 'lon': -0.1278},
            'timezone': 0,
            'sys': {'country': 'GB', 'sunrise': now - 21600, 'sunset': now + 21600},
            'name': city.title()
        }

    @staticmethod
    def _dummy_forecast(city: str, units: str = 'metric') -> Dict:
        base_temp = 18.0 if units == 'metric' else 64.4
        items = []
        for day_offset in range(1, 6):
            timestamp = int((datetime.now() + timedelta(days=day_offset)).timestamp())
            items.append({
                'dt': timestamp,
                'main': {'temp': base_temp + day_offset},
                'weather': [{'description': 'Light clouds', 'icon': '02d'}]
            })
        return {'list': items}

    @staticmethod
    def _dummy_uv_index(lat: float, lon: float) -> Dict:
        return {'value': 4.5}

    @staticmethod
    def _dummy_air_quality(lat: float, lon: float) -> Dict:
        return {
            'list': [{
                'main': {'aqi': 2},
                'components': {'pm2_5': 5.0, 'pm10': 10.0, 'no2': 8.0, 'o3': 12.0, 'so2': 1.0}
            }]
        }

    @staticmethod
    def get_current_weather(city: str, units: str = 'metric') -> Optional[Dict]:
        """Get current weather data"""
        if WeatherAPI._use_dummy_data():
            return WeatherAPI._dummy_current_weather(city, units)
        try:
            url = f"{WeatherAPI.BASE_URL}/weather"
            params = {'q': city, 'appid': WeatherAPI.API_KEY, 'units': units}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching current weather: {e}")
            return WeatherAPI._dummy_current_weather(city, units)
    
    @staticmethod
    def get_forecast(city: str, units: str = 'metric') -> Optional[Dict]:
        """Get 5-day weather forecast"""
        if WeatherAPI._use_dummy_data():
            return WeatherAPI._dummy_forecast(city, units)
        try:
            url = f"{WeatherAPI.BASE_URL}/forecast"
            params = {'q': city, 'appid': WeatherAPI.API_KEY, 'units': units}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching forecast: {e}")
            return WeatherAPI._dummy_forecast(city, units)
    
    @staticmethod
    def get_uv_index(lat: float, lon: float) -> Optional[Dict]:
        """Get UV index data"""
        if WeatherAPI._use_dummy_data():
            return WeatherAPI._dummy_uv_index(lat, lon)
        try:
            url = f"{WeatherAPI.BASE_URL}/uvi"
            params = {'lat': lat, 'lon': lon, 'appid': WeatherAPI.API_KEY}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching UV index: {e}")
            return WeatherAPI._dummy_uv_index(lat, lon)
    
    @staticmethod
    def get_air_quality(lat: float, lon: float) -> Optional[Dict]:
        """Get air quality data"""
        if WeatherAPI._use_dummy_data():
            return WeatherAPI._dummy_air_quality(lat, lon)
        try:
            url = f"{WeatherAPI.BASE_URL}/air_pollution"
            params = {'lat': lat, 'lon': lon, 'appid': WeatherAPI.API_KEY}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching air quality: {e}")
            return WeatherAPI._dummy_air_quality(lat, lon)

class GoogleImageAPI:
    """Get city images from Google Custom Search API"""
    
    # Use environment variables or add your keys here
    API_KEY = os.getenv('GOOGLE_API_KEY', 'your_google_api_key_here')
    SEARCH_ENGINE_ID = os.getenv('GOOGLE_SEARCH_ENGINE_ID', 'your_search_engine_id_here')
    
    @staticmethod
    def get_city_image(city: str) -> Optional[str]:
        """Get a city image URL"""
        if not GoogleImageAPI.API_KEY or 'your_google_api_key' in GoogleImageAPI.API_KEY.lower() or \
           not GoogleImageAPI.SEARCH_ENGINE_ID or 'your_search_engine_id' in GoogleImageAPI.SEARCH_ENGINE_ID.lower():
            return ''
        try:
            query = f"{city} city landscape 1920x1080"
            url = "https://www.googleapis.com/customsearch/v1"
            params = {
                'key': GoogleImageAPI.API_KEY,
                'cx': GoogleImageAPI.SEARCH_ENGINE_ID,
                'q': query,
                'searchType': 'image',
                'imgSize': 'xlarge',
                'start': 1
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            items = data.get("items", [])
            if items:
                return items[0]['link']
            return ''
        except Exception as e:
            logger.error(f"Error fetching city image: {e}")
            return ''

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def get_weather_emoji(description: str) -> str:
    """Get emoji based on weather description"""
    emojis = {
        'clear': '☀️',
        'cloud': '☁️',
        'rain': '🌧️',
        'drizzle': '🌦️',
        'thunderstorm': '⛈️',
        'snow': '❄️',
        'mist': '🌫️',
        'smoke': '💨',
        'haze': '🌫️',
        'dust': '🌪️',
        'fog': '🌫️',
        'sand': '🌪️',
        'ash': '💨',
        'squall': '💨',
        'tornado': '🌪️'
    }
    
    description_lower = description.lower()
    for key, emoji in emojis.items():
        if key in description_lower:
            return emoji
    return '🌡️'

def get_air_quality_level(aqi: int) -> tuple:
    """Get air quality level and color"""
    levels = {
        1: ('Good', '#2ecc71', 'green'),
        2: ('Fair', '#f39c12', 'yellow'),
        3: ('Moderate', '#f1c40f', 'orange'),
        4: ('Poor', '#e74c3c', 'red'),
        5: ('Very Poor', '#8b0000', 'darkred')
    }
    return levels.get(aqi, ('Unknown', '#95a5a6', 'gray'))

def get_uv_index_level(uv: float) -> str:
    """Get UV index level description"""
    if uv < 3:
        return "Low"
    elif uv < 6:
        return "Moderate"
    elif uv < 8:
        return "High"
    elif uv < 11:
        return "Very High"
    else:
        return "Extreme"
