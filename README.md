# GeoWeather Desktop App

A Tkinter app that looks up a place and displays its current temperature and weather conditions.

**GitHub topics:** `python`, `tkinter`, `weather`, `open-meteo`, `geocoding`

## Methodology

The app accepts a city name or a supported latitude/longitude pair. City lookup takes the first result from Nominatim using OpenStreetMap data. The app queries the Open-Meteo forecast endpoint for current conditions and maps its weather code to a description. The selected version uses public endpoints and has no API key configuration. There is no local dataset or trained model.

## Installation

From the repository root in PowerShell, use a Python environment that supports the listed packages.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Versions are unpinned. Runtime and version compatibility have yet to be tested.

## Execution and providers

Run `.\.venv\Scripts\python.exe -m jupyter notebook geoweather2.0.ipynb` and run its main cell with a Python installation that includes Tkinter and access to a desktop session. Internet access is needed for live lookups. The notebook uses the existing `WeatherForecaster/1.0` application identifier with the original contact address removed.

The Nominatim request uses the public OpenStreetMap service. Its usage policy requires an identifying User-Agent, attribution, and a maximum of one request per second. The existing GUI has no enforced request limit or result cache. Use coordinates for local demonstrations to bypass geocoding, and review the policy before enabling city lookup in a distributed app. Map data © OpenStreetMap contributors. Weather data from Open-Meteo. [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/) · [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) · [Open-Meteo API documentation](https://open-meteo.com/en/docs)

## Results and limitations

The notebook contains a working-flow implementation for current conditions. Live requests and GUI behavior have yet to be tested during preparation. City search uses the first match, and network requests run synchronously in the GUI.

## Follow-up work

Add visible provider attribution in the GUI, geocoding rate limiting and caching, request timeouts, and background requests. Offer candidate selection for ambiguous place names.
