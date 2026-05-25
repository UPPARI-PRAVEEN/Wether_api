from django.shortcuts import render
from django.contrib import messages
from django.http import JsonResponse
from .utils import (
    WeatherAPI, GoogleImageAPI, SearchHistory, Favorites, WeatherCache,
    celsius_to_fahrenheit, get_weather_emoji, get_air_quality_level,
    get_uv_index_level
)
import json
from datetime import datetime

def home(request):
    """Main weather page with current weather and extended info"""
    city = request.POST.get('city', 'london').strip()
    units = request.POST.get('units', 'metric')
    
    # Add to search history
    SearchHistory.add(city)
    
    # Check cache first
    cached_data = WeatherCache.get_cached(city)
    if cached_data:
        current_data = cached_data
    else:
        current_data = WeatherAPI.get_current_weather(city, units)
    
    if not current_data:
        messages.error(request, f'Weather data for "{city}" not found. Please check the city name.')
        return render(request, 'index.html', {
            'exception_occurred': True,
            'history': SearchHistory.get_all(),
            'favorites': Favorites.get_all(),
        })
    
    # Cache the data
    WeatherCache.set_cache(city, current_data)
    
    # Extract current weather info
    try:
        description = current_data['weather'][0]['description'].title()
        icon_code = current_data['weather'][0]['icon']
        temp = round(current_data['main']['temp'], 1)
        feels_like = round(current_data['main']['feels_like'], 1)
        temp_min = round(current_data['main']['temp_min'], 1)
        temp_max = round(current_data['main']['temp_max'], 1)
        pressure = current_data['main']['pressure']
        humidity = current_data['main']['humidity']
        wind_speed = current_data['wind']['speed']
        windgust = current_data['wind'].get('gust', 'N/A')
        visibility = round(current_data.get('visibility', 0) / 1000, 1)
        cloudiness = current_data.get('clouds', {}).get('all', 0)
        
        # Get coordinates for UV and air quality
        lat = current_data['coord']['lat']
        lon = current_data['coord']['lon']
        timezone = current_data.get('timezone', 0)
        sunrise = datetime.fromtimestamp(current_data.get('sys', {}).get('sunrise', 0))
        sunset = datetime.fromtimestamp(current_data.get('sys', {}).get('sunset', 0))
        
        # Convert temperature if needed
        if units == 'imperial':
            temp_display = f"{temp}°F"
            feels_like_display = f"{feels_like}°F"
            temp_range = f"{temp_min}°F - {temp_max}°F"
            wind_unit = "mph"
        else:
            temp_display = f"{temp}°C"
            feels_like_display = f"{feels_like}°C"
            temp_range = f"{temp_min}°C - {temp_max}°C"
            wind_unit = "m/s"
        
        # Get city image
        image_url = GoogleImageAPI.get_city_image(city) or ''
        
        # Get UV Index
        uv_data = WeatherAPI.get_uv_index(lat, lon)
        uv_index = None
        uv_level = None
        if uv_data:
            uv_index = round(uv_data.get('value', 0), 1)
            uv_level = get_uv_index_level(uv_index)
        
        # Get Air Quality
        air_quality_data = WeatherAPI.get_air_quality(lat, lon)
        aqi = None
        aqi_level = None
        aqi_color = None
        pollutants = {}
        if air_quality_data and air_quality_data.get('list'):
            aqi = air_quality_data['list'][0].get('main', {}).get('aqi')
            aqi_level, aqi_color, _ = get_air_quality_level(aqi) if aqi else ('Unknown', '#95a5a6', 'gray')
            components = air_quality_data['list'][0].get('components', {})
            pollutants = {
                'PM2.5': round(components.get('pm2_5', 0), 1),
                'PM10': round(components.get('pm10', 0), 1),
                'NO₂': round(components.get('no2', 0), 1),
                'O₃': round(components.get('o3', 0), 1),
                'SO₂': round(components.get('so2', 0), 1),
            }
        
        # Get Forecast
        forecast_data = WeatherAPI.get_forecast(city, units)
        forecast_list = []
        if forecast_data:
            for item in forecast_data['list'][::8]:  # Get every 24 hours
                timestamp = datetime.fromtimestamp(item['dt'])
                temp_f = round(item['main']['temp'], 1)
                desc = item['weather'][0]['description'].title()
                icon = item['weather'][0]['icon']
                forecast_list.append({
                    'date': timestamp.strftime('%a, %b %d'),
                    'temp': f"{temp_f}{'°F' if units == 'imperial' else '°C'}",
                    'description': desc,
                    'icon': icon,
                    'emoji': get_weather_emoji(desc)
                })
        
        is_favorite = Favorites.is_favorite(city)
        
        context = {
            'description': description,
            'emoji': get_weather_emoji(description),
            'temp': temp_display,
            'feels_like': feels_like_display,
            'temp_range': temp_range,
            'pressure': pressure,
            'humidity': humidity,
            'wind_speed': round(wind_speed, 1),
            'windgust': round(windgust, 1) if windgust != 'N/A' else 'N/A',
            'visibility': visibility,
            'cloudiness': cloudiness,
            'city': current_data['name'],
            'country': current_data.get('sys', {}).get('country', ''),
            'image_url': image_url,
            'exception_occurred': False,
            'icon': icon_code,
            'units': units,
            'day': datetime.now().strftime('%A, %B %d, %Y'),
            'sunrise': sunrise.strftime('%I:%M %p'),
            'sunset': sunset.strftime('%I:%M %p'),
            'timezone_offset': timezone // 3600,
            'uv_index': uv_index,
            'uv_level': uv_level,
            'aqi': aqi,
            'aqi_level': aqi_level,
            'aqi_color': aqi_color,
            'pollutants': pollutants,
            'forecast': forecast_list,
            'history': SearchHistory.get_all(),
            'favorites': Favorites.get_all(),
            'is_favorite': is_favorite,
        }
        
        return render(request, 'index.html', context)
    
    except KeyError as e:
        messages.error(request, f'Error parsing weather data: {str(e)}')
        return render(request, 'index.html', {
            'exception_occurred': True,
            'history': SearchHistory.get_all(),
            'favorites': Favorites.get_all(),
        })

def compare_cities(request):
    """Compare weather between multiple cities"""
    if request.method == 'POST':
        cities_str = request.POST.get('cities', '')
        units = request.POST.get('units', 'metric')
        cities = [c.strip() for c in cities_str.split(',') if c.strip()]
        
        if not cities:
            return render(request, 'compare.html', {'error': 'Please enter at least one city'})
        
        comparison_data = []
        for city in cities:
            weather_data = WeatherAPI.get_current_weather(city, units)
            if weather_data:
                temp = round(weather_data['main']['temp'], 1)
                comparison_data.append({
                    'city': weather_data['name'],
                    'country': weather_data.get('sys', {}).get('country', ''),
                    'temp': f"{temp}{'°F' if units == 'imperial' else '°C'}",
                    'description': weather_data['weather'][0]['description'].title(),
                    'emoji': get_weather_emoji(weather_data['weather'][0]['description']),
                    'humidity': weather_data['main']['humidity'],
                    'wind_speed': round(weather_data['wind']['speed'], 1),
                })
        
        return render(request, 'compare.html', {
            'comparison_data': comparison_data,
            'units': units,
        })
    
    return render(request, 'compare.html')

def add_favorite(request, city):
    """Add city to favorites"""
    Favorites.add(city)
    messages.success(request, f'{city} added to favorites!')
    return render(request, 'index.html', {
        'history': SearchHistory.get_all(),
        'favorites': Favorites.get_all(),
    })

def remove_favorite(request, city):
    """Remove city from favorites"""
    Favorites.remove(city)
    messages.success(request, f'{city} removed from favorites!')
    return render(request, 'index.html', {
        'history': SearchHistory.get_all(),
        'favorites': Favorites.get_all(),
    })

def get_favorites_json(request):
    """Get favorites as JSON for AJAX"""
    return JsonResponse({'favorites': Favorites.get_all()})

def get_history_json(request):
    """Get search history as JSON for AJAX"""
    return JsonResponse({'history': SearchHistory.get_all()})

def clear_history(request):
    """Clear all search history"""
    SearchHistory.clear()
    messages.success(request, 'Search history cleared!')
    return render(request, 'index.html', {
        'history': SearchHistory.get_all(),
        'favorites': Favorites.get_all(),
    })