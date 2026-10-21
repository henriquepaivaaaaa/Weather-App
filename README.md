# Weather Dashboard ☀️

A Streamlit web app that shows the current weather, the next few hours and a 5-day forecast for any city in the world, powered by [WeatherAPI](https://www.weatherapi.com/).

The interface adapts to the time of day: the colour palette and background image change between **morning**, **afternoon** and **night**.

## Features

- **City search** with a country selector (flag emojis included). The city/country pair is validated against WeatherAPI before the forecast is shown.
- **Popular cities** dashboard (Paris, New York, Rome, London, Tokyo) with live temperature, daily high/low and a photo that matches the current condition (sunny, cloudy, rainy, snowy or night).
- **Weather detail page** with:
  - Current temperature, feels-like, daily high/low and condition
  - Humidity, wind speed, chance of rain, and sunset (daytime) or sunrise (night)
  - Next 5 hours
  - 5-day forecast
- **Live clock** that refreshes every 60 seconds.
- **Time-based theming** (morning / afternoon / night) with frosted-glass panels, styled in `weather.css`.

## Project structure

```
weather_dashboard/
├── app.py                  # Home page: header, search form, popular cities
├── library.py              # Helpers: palettes, validation, API checks, clock, hourly forecast
├── weather.css             # Custom styling
├── requirements.txt        # Python dependencies
├── .env                    # Your API key (not committed)
├── .gitignore
├── .streamlit/
│   └── config.toml         # Streamlit settings (static file serving)
├── Pages/
│   └── weather_card.py     # Weather detail page for the searched city
├── Imagens/                # Popular-city photos: <City>_<Condition>.jpg
│   ├── Paris_Sunny.jpg
│   ├── Paris_Cloudy.jpg
│   ├── Paris_Rainy.jpg
│   ├── Paris_Snowy.jpg
│   ├── Paris_Night.jpg
│   └── ...                 # same set for New+York, Rome, London, Tokyo
└── Static/
    └── Imagens/            # Page backgrounds
        ├── morning_time.jpg
        ├── day_time.jpg
        └── night_time.jpg
```

Folder and file names are referenced directly in the code, so keep them exactly as they are, including capitalisation. The popular-city images use the names in `FAVORITE_CITY`, so New York's files are `New+York_Sunny.jpg`, `New+York_Night.jpg`, and so on.

## Requirements

- Python 3.10 or newer
- A free API key from [weatherapi.com](https://www.weatherapi.com/signup.aspx)
- The packages in `requirements.txt`: `streamlit`, `requests`, `python-dotenv`, `regex` and `pycountry`

A recent Streamlit release is needed, because the app uses `st.fragment`, `st.switch_page(..., query_params=...)`, the `shortcut` option of `st.form_submit_button` and `accept_new_options` on `st.selectbox`.

## Setup

1. **Clone the repository:**

   ```bash
   git clone <your-repo-url>
   cd weather_dashboard
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install the dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key.** Create a `.env` file in the project root:

   ```
   WEATHER_API_KEY=your_api_key_here
   ```

5. **Run the app:**

   ```bash
   streamlit run app.py
   ```

   The app opens at `http://localhost:8501`.

## How it works

1. `app.py` loads `weather.css`, picks a palette and background based on the current hour, and renders the search form and the popular cities.
2. When you submit a search, `found_correct_location()` in `library.py` queries WeatherAPI twice (city only, then city plus country) and continues only if both resolve to the same place.
3. The app navigates to `Pages/weather_card.py`, passing `current_city` and `current_country` as query parameters.
4. `weather_card.py` requests a 5-day forecast and builds the hero card, hourly strip and forecast cards. It themes the page using the **city's local time**, not yours.

### Time-of-day themes

| Period    | Hours       |
|-----------|-------------|
| Morning   | 06:00–11:59 |
| Afternoon | 12:00–18:59 |
| Night     | 19:00–05:59 |

## Configuration

- **Popular cities:** edit `FAVORITE_CITY` and `FAVORITE_COUNTRY` in `app.py` and add matching images to `Imagens/`.
- **Colours:** edit the palettes in `color_pallete()` in `library.py`.
- **Layout and styling:** edit `weather.css`.
- **Condition grouping:** the `WEATHER` dictionary in `app.py` maps WeatherAPI condition codes to Sunny, Cloudy, Rainy and Snowy.
- **Streamlit settings:** `.streamlit/config.toml` enables static file serving (`enableStaticServing = true`).

## Known limitations

- Searches use the spelling WeatherAPI recognises. For example, searching for "Porto" in Portugal may fail, while "Oporto" works.
- The home page makes one API request per popular city on every load, so heavy use may hit your plan's rate limit.

## Troubleshooting

| Problem | Likely cause |
|---|---|
| `No matching location found.` | The city doesn't exist in the selected country, or the spelling differs from WeatherAPI's |
| `No internet connection...` | Check your network connection |
| `KeyError` on the home page | Missing or invalid `WEATHER_API_KEY` in `.env` |
| Missing popular-city photos | File names don't match the `Imagens/<City>_<Condition>.jpg` pattern |
| Page not found after searching | The detail page isn't at `Pages/weather_card.py` |
| Background image not showing | Check `Static/Imagens/` contains `morning_time.jpg`, `day_time.jpg` and `night_time.jpg` |

## Credits

- Weather data: [WeatherAPI.com](https://www.weatherapi.com/)
- Built with [Streamlit](https://streamlit.io/)