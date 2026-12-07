# GeoWeather Desktop App

![Tkinter](https://img.shields.io/badge/Tkinter-3776AB?style=flat) ![Requests](https://img.shields.io/badge/Requests-235789?style=flat) ![Open-Meteo](https://img.shields.io/badge/Open--Meteo-0B8AC4?style=flat)

A Tkinter desktop app that looks up a city and displays current temperature and a human-readable weather description.

[Workflow](#architecture-and-workflow) · [Run locally](#installation) · [Historical results](#historical-results)

## Problem

A simple desktop lookup can show current conditions without requiring users to enter geographic coordinates or configure an API key for the selected endpoints.

## Objectives

- Resolve a city name into coordinates through Nominatim.
- Retrieve and display current conditions from Open-Meteo.

## Key features

- City search through a Tkinter entry field and request button.
- Current temperature and weather-code descriptions.
- Status feedback for missing locations and request failures.

## Technology stack

Tkinter for the desktop interface, Requests for HTTP, Nominatim for place search, and Open-Meteo for current weather.

## Methodology

The app strips the entered text and sends it as a search query to Nominatim. For repeated normalized city names it reuses cached results. It takes the first result’s latitude and longitude, requests current weather from Open-Meteo, and maps the response’s weather code to a readable description.

## Architecture and workflow

```mermaid
flowchart TD
    A["Enter a city in Tkinter"] --> X["Check the session cache"]
    X --> B["Rate-limited query to the configured provider on a cache miss"]
    X --> C["Read cached coordinates on a cache hit"]
    B --> C
    B --> D["Show a location error if lookup fails"]
    C --> E["Request current conditions from Open-Meteo"]
    E --> F["Read temperature and map the weather code"]
    F --> G["Update the Tkinter label"]
    E --> H["Show a weather lookup error on failure"]
```

## Repository structure

| File | Purpose |
|---|---|
| [`geoweather2.0.ipynb`](geoweather2.0.ipynb) | Tkinter interface and provider request logic. |
| [`geocoding.py`](geocoding.py) | Configurable geocoding client with pacing and caching. |
| [`tests/`](tests/) | Mocked geocoding checks. |
| [`requirements.txt`](requirements.txt) | Direct Python dependencies and Jupyter tooling. |
| [`.gitignore`](.gitignore) | Excludes local data, credentials, and generated artifacts. |

## Installation

From the repository root in PowerShell, create a virtual environment and install the [listed dependencies](requirements.txt).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Dependency versions are unpinned. Runtime compatibility has yet to be verified.

## Usage

Set `GEOWEATHER_GEOCODING_URL` to the HTTPS search endpoint of a Nominatim-compatible provider you are authorized to use. The app has no default geocoder. Replace the illustrative URL below before starting Jupyter.

```powershell
$env:GEOWEATHER_GEOCODING_URL = "https://geocoder.example.invalid/search"
.\.venv\Scripts\python.exe -m jupyter notebook geoweather2.0.ipynb
```

Run the main cell from a desktop session with Tkinter. Enter a city name and select **Get Weather**. Change the environment setting and restart Jupyter to switch providers without changing the code. Use city names only. Do not send private addresses or confidential text to a public geocoding service.

### Geocoding limits

The app sends requests only after a user selects **Get Weather**. It uses an application-specific User-Agent without a personal contact address, serializes requests, spaces uncached request starts by at least one second, and caches repeated city searches for the running session. OpenStreetMap attribution appears in the window. The configured endpoint must accept Nominatim-style JSON search.

The public OpenStreetMap Nominatim limit applies across **all instances of an application**. This desktop limiter is local to one running instance. For a distributed app, use an authorized provider or a shared geocoding service with application-wide throttling and caching before enabling live city lookup. These local safeguards do not establish provider-policy compliance for a deployment. [Official Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/)

### Lightweight verification

```powershell
python -m unittest discover -s tests -v
```

The tests mock geocoding requests and the pacing clock. They do not contact any live service.

## Dataset and inputs

The app reads live provider responses. There is no bundled dataset or trained model. The selected public Open-Meteo endpoint is called without an API key. [Open-Meteo Forecast API](https://open-meteo.com/en/docs)

## Historical results

This application has no historical model metrics. Its GUI and live provider responses have yet to be runtime-verified during preparation.

## Known limitations

- The first geocoding match is used, which can be ambiguous for places with the same name.
- Requests run synchronously. The in-memory cache is cleared when the session ends, and the configured provider can impose additional limits.

## Future improvements

- Move requests off the UI thread and offer disambiguation or a direct coordinate entry mode.

## Acknowledgements and attribution

Map data © OpenStreetMap contributors. Weather data from Open-Meteo. [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) · [Open-Meteo API documentation](https://open-meteo.com/en/docs)
