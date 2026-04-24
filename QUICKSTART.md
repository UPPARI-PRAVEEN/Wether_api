# Advanced Weather Django App - Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Development Server
```bash
python manage.py runserver
```

### 3. Open in Browser
```
http://127.0.0.1:8000/
```

## ✨ What to Try First

1. **Search a City**
   - Type "London" in the search box
   - Click Search
   - See real-time weather data with background image

2. **Add to Favorites**
   - Click the star icon in the weather card
   - City saves to favorites (visible in right sidebar)

3. **Compare Cities**
   - Click "Compare Cities" in the navigation
   - Enter: London, Paris, Tokyo
   - See side-by-side weather comparison

4. **Change Temperature Units**
   - Select "°F (Fahrenheit)" from dropdown
   - Click Search
   - Temperature converts automatically

5. **Check Air Quality**
   - Scroll down to see Environmental Data section
   - View UV Index and Air Quality Index
   - See pollutant measurements

## 📁 Project Files

| File | Purpose |
|------|---------|
| `views.py` | Main application logic |
| `utils.py` | API clients and utilities |
| `urls.py` | Route definitions |
| `index.html` | Main weather page |
| `compare.html` | City comparison page |
| `settings.py` | Django configuration |

## 🔑 API Keys

**Current keys are test/demo keys. For production:**

1. Get OpenWeatherMap API key:
   - Visit: https://openweathermap.org/api
   - Sign up and get your API key
   - Replace in `utils.py`

2. Get Google Custom Search API key:
   - Visit: https://console.cloud.google.com
   - Create a search engine
   - Get API key and Search Engine ID
   - Replace in `utils.py`

## 📊 Generated Data Files

After first run, these files are auto-created:

- `search_history.json` - Your search history
- `favorites.json` - Your favorite cities
- `weather_cache.json` - Cached API responses

## 🧪 Testing the App

### Test 1: Basic Search
```
Input: "New York"
Expected: Shows temperature, humidity, wind speed, forecast
```

### Test 2: Favorites
```
1. Search "Tokyo"
2. Click star icon
3. Check sidebar - "Tokyo" appears in Favorites
4. Click "Tokyo" in sidebar - shows weather again
```

### Test 3: Weather Comparison
```
1. Go to Compare Cities page
2. Enter: "London, Paris, Berlin"
3. See all three cities' weather side-by-side
```

### Test 4: Unit Conversion
```
1. Select "°C (Celsius)" - Search "Berlin"
2. Note the temperature
3. Select "°F (Fahrenheit)" - Search "Berlin"
4. Temperature should be converted
```

## 🐛 Troubleshooting

### Issue: "Module not found" error
**Solution:** Run `pip install -r requirements.txt`

### Issue: "API key is invalid"
**Solution:** 
- Get fresh API keys from OpenWeatherMap and Google Cloud
- Update `utils.py` with new keys

### Issue: "No JSON files created"
**Solution:** This is normal - files are created on first search

### Issue: Changes not visible
**Solution:** Restart Django server with `python manage.py runserver`

## 📈 Next Steps

1. Customize the UI in `templates/index.html`
2. Add more weather data in `utils.py`
3. Create an API endpoint for mobile apps
4. Add weather alerts for cities
5. Deploy to production (Heroku, AWS, etc.)

## 🎯 Advanced Topics

### Add a New Feature
1. Add method to `WeatherAPI` class
2. Call method from `views.py`
3. Pass data to template
4. Update HTML to display

### Example: Add Humidity Chart
```python
# In views.py
humidity_data = calculate_humidity_for_week(city)

# In context
context = {..., 'humidity_data': humidity_data}

# In template
<div>{{ humidity_data }}</div>
```

### Deploy to Heroku
```bash
heroku login
heroku create your-app-name
git push heroku main
```

## 📞 Support

For issues or questions:
1. Check the error message carefully
2. Ensure API keys are correct
3. Test in incognito/private mode
4. Clear browser cache
5. Restart Django server

## 📚 Documentation

Full documentation available in `ADVANCED_FEATURES.md`

---

**Happy weather tracking!** 🌤️
