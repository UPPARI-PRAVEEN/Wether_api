# Advanced Weather Django Application

A fully-featured, database-free weather application built with Django, featuring multiple API integrations, JSON-based data storage, and an advanced user interface.

## 🌟 Key Features

### Core Weather Data
- ✅ **Current Weather** - Real-time temperature, humidity, wind speed, pressure, visibility
- ✅ **5-Day Forecast** - Weather predictions for the next 5 days
- ✅ **UV Index** - Sun protection recommendations
- ✅ **Air Quality Data** - AQI level and pollutant measurements (PM2.5, PM10, NO₂, O₃, SO₂)
- ✅ **Sunrise/Sunset Times** - Based on location and timezone

### Advanced Features
- ✅ **Favorite Cities** - Save favorite locations for quick access (JSON-based)
- ✅ **Search History** - Track recent searches (auto-limited to 20 entries)
- ✅ **Weather Comparison** - Compare weather across multiple cities simultaneously
- ✅ **Temperature Unit Conversion** - Switch between Celsius and Fahrenheit
- ✅ **Smart Caching** - 10-minute API response cache to reduce requests
- ✅ **City Images** - Dynamic background images for each city
- ✅ **Responsive Design** - Works seamlessly on desktop, tablet, and mobile

### Data Management (No Database Required!)
- 📁 **JSON File Storage** - All data stored locally in JSON files
- 🔒 **Search History File** - `search_history.json`
- 💚 **Favorites File** - `favorites.json`
- ⏱️ **Cache File** - `weather_cache.json`
- 🧹 **Auto-cleanup** - Automatic removal of old cache entries

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 📦 Architecture

### Project Structure
```
weatherdjango/
├── weather/                          # Main Django project
│   ├── settings.py                  # Django configuration (no DB!)
│   ├── urls.py                      # Main URL routes
│   ├── wsgi.py                      # WSGI configuration
│   └── asgi.py                      # ASGI configuration
├── weatherapp/                       # Weather application
│   ├── views.py                     # View logic (home, compare, favorites)
│   ├── urls.py                      # App-specific routes
│   ├── utils.py                     # Core utilities & API clients
│   ├── migrations/                  # (Empty - no DB models)
│   └── templates/
│       ├── index.html               # Main weather page
│       └── compare.html             # Weather comparison page
├── search_history.json              # Search history (auto-generated)
├── favorites.json                   # Favorite cities (auto-generated)
├── weather_cache.json               # API cache (auto-generated)
└── manage.py                        # Django management script
```

## 🔌 API Integrations

### 1. OpenWeatherMap API (Main Weather Data)
- **Current Weather**: Real-time conditions
- **Forecast**: 5-day weather forecast
- **UV Index**: Solar radiation levels
- **Air Pollution**: Air quality and pollutant data

### 2. Google Custom Search API
- **City Images**: Beautiful background photos for each location

## 📝 File-Based Data Storage

### 1. Search History (`search_history.json`)
- Stores up to 20 most recent searches
- Auto-sorted by timestamp (newest first)
- Format:
```json
[
  {"city": "London", "timestamp": "2024-04-24T10:30:45.123456"},
  {"city": "Paris", "timestamp": "2024-04-24T10:25:30.654321"}
]
```

### 2. Favorites (`favorites.json`)
- Stores user's favorite cities
- Quick access for repeated searches
- Format:
```json
[
  {"city": "Tokyo", "added_at": "2024-04-20T15:45:00"},
  {"city": "Sydney", "added_at": "2024-04-18T08:30:00"}
]
```

### 3. Weather Cache (`weather_cache.json`)
- Caches API responses for 10 minutes
- Reduces API quota usage
- Auto-limited to 50 cities
- Format:
```json
[
  {
    "city": "London",
    "data": {...full weather data...},
    "timestamp": "2024-04-24T10:30:45.123456"
  }
]
```

## 🛣️ URL Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET/POST | Main weather page |
| `/compare/` | GET/POST | Compare multiple cities |
| `/add-favorite/<city>/` | GET | Add city to favorites |
| `/remove-favorite/<city>/` | GET | Remove city from favorites |
| `/api/favorites/` | GET | Get favorites as JSON (API) |
| `/api/history/` | GET | Get search history as JSON (API) |
| `/clear-history/` | GET | Clear all search history |

## 🎨 UI Features

### Main Page (index.html)
- **Navigation Bar**: App title, comparison link, clear history button
- **Search Box**: City input with unit selection (°C/°F)
- **Current Weather Card**: Large temperature display with emoji, formatted description
- **Weather Details Grid**: Temperature range, humidity, wind speed, cloudiness, visibility, pressure
- **5-Day Forecast**: Weather cards showing date, emoji, temperature, and conditions
- **Environmental Data**: UV index & air quality with color coding
- **Pollutants Display**: PM2.5, PM10, NO₂, O₃, SO₂ measurements
- **Sunrise/Sunset Times**: Location-specific timing
- **Favorite Button**: Star icon to add/remove from favorites
- **Sidebar**: Recent searches and favorite cities for quick access

### Comparison Page (compare.html)
- Gradient background design
- Side-by-side weather cards for multiple cities
- Real-time comparison of conditions
- Supports up to 5 cities in one query

## 🔧 Configuration

### API Keys (in `utils.py`)
```python
# OpenWeatherMap API
API_KEY = "067e4129da152c2dc3f105e9bf040c72"

# Google Custom Search API
API_KEY = "AIzaSyC3ovRQv4qptg-TnteV1rlb5TcNTmPQbaM"
SEARCH_ENGINE_ID = "a29b5a9437cb242e2"
```

**Note**: These are test API keys. Replace with your own for production.

## 🎯 Advanced Features Explained

### 1. Smart Caching System
- Automatically caches API responses for 10 minutes
- Checks cache before making new API calls
- Reduces API quota usage and improves response time

### 2. Temperature Conversion
- Seamless conversion between Celsius and Fahrenheit
- Utility functions: `celsius_to_fahrenheit()`, `fahrenheit_to_celsius()`

### 3. Weather Emoji System
- Automatically selects appropriate emoji based on weather description
- 15+ weather conditions supported
- Enhanced visual representation

### 4. Air Quality Levels
- 5-level AQI scale: Good, Fair, Moderate, Poor, Very Poor
- Color-coded display for quick assessment
- Individual pollutant measurements

### 5. UV Index Levels
- Categorized: Low, Moderate, High, Very High, Extreme
- Health recommendations based on level

## 📊 Data Classes and Utilities

### `JSONStorage`
- File-based data persistence
- Methods: `load_data()`, `save_data()`, `ensure_file_exists()`

### `WeatherCache`
- API response caching mechanism
- Methods: `get_cached()`, `set_cache()`

### `SearchHistory`
- Manages search history
- Methods: `add()`, `get_all()`, `clear()`

### `Favorites`
- Manages favorite cities
- Methods: `add()`, `remove()`, `get_all()`, `is_favorite()`

### `WeatherAPI`
- OpenWeatherMap API client
- Methods: `get_current_weather()`, `get_forecast()`, `get_uv_index()`, `get_air_quality()`

### `GoogleImageAPI`
- Image search functionality
- Methods: `get_city_image()`

## 🚨 Error Handling

- **Invalid City**: Displays error message and suggests checking city name
- **API Failures**: Graceful fallback with error logging
- **Cache Expiry**: Automatic refresh when cache expires
- **Network Issues**: Timeout handling (10 seconds)

## 📈 Performance Optimizations

1. **API Caching**: 10-minute cache reduces redundant API calls
2. **Lazy Loading**: Images load asynchronously
3. **Responsive Grid**: CSS Grid for optimal layout on all devices
4. **File-Based Storage**: No database overhead
5. **Efficient JSON Management**: Auto-limiting stored entries

## 🌐 Browser Compatibility

- ✅ Chrome/Edge (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 📱 Responsive Design

- **Desktop** (1200px+): 2-column layout with sidebar
- **Tablet** (768px-1199px): Single column layout
- **Mobile** (< 768px): Full-width responsive design
- **Compact** (< 480px): Touch-optimized buttons and spacing

## 🔐 Security Notes

1. API keys are exposed in code (test keys) - use environment variables for production
2. No user authentication required
3. No sensitive data storage
4. All API calls use HTTPS

## 🚀 Deployment

### For Production:

1. Set `DEBUG = False` in `settings.py`
2. Update `ALLOWED_HOSTS` with your domain
3. Secure API keys using environment variables
4. Use a production WSGI server (Gunicorn, uWSGI)
5. Set up proper logging and monitoring

Example with environment variables:
```python
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('OPENWEATHER_API_KEY')
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
```

## 📝 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this application. Some ideas:

- Weather alerts system
- Geolocation auto-detection
- Weather widgets
- Dark/Light theme toggle
- Historical weather data
- Weather API webhooks
- Mobile app version

## 📚 Dependencies

See `requirements.txt` for complete list:
- Django 5.0.7
- Requests 2.32.3
- Other utilities

## ❓ FAQ

**Q: Why no database?**
A: This app stores all user data (history, favorites) in JSON files for simplicity and offline capability.

**Q: Can I use this in production?**
A: Yes, but secure your API keys and consider using a caching layer (Redis).

**Q: How do I add more weather data?**
A: Add new methods to `WeatherAPI` class in `utils.py` and call from views.

**Q: Can I customize the UI?**
A: Yes! All CSS is in `index.html` and `compare.html` - feel free to modify.

---

**Made with ❤️ for weather enthusiasts**
