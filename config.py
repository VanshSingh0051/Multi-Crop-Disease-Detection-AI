import os

# Set your OpenWeatherMap API key as an environment variable before running:
#   Windows:  set WEATHER_API_KEY=your_key_here
#   Mac/Linux: export WEATHER_API_KEY=your_key_here
weather_api_key = os.environ.get("WEATHER_API_KEY", "")
