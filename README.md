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

The app strips the entered text and sends it as a search query to Nominatim. It takes the first result’s latitude and longitude, requests current weather from Open-Meteo, and maps the response’s weather code to a readable description.

## Architecture and workflow

```mermaid
flowchart TD
    A["Enter a city in Tkinter"] --> B["Query Nominatim with the application User-Agent"]
    B --> C["Read coordinates from the first result"]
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

```powershell
.\.venv\Scripts\python.exe -m jupyter notebook geoweather2.0.ipynb
```

Run the main cell using a Python installation with Tkinter and a desktop session. Enter a city name and select **Get Weather**. Internet access is needed. The separate coordinate regex is unused, so entering coordinates does not bypass Nominatim.

## Dataset and inputs

The app reads live provider responses. There is no bundled dataset or trained model. The selected public Open-Meteo endpoint is called without an API key. [Open-Meteo Forecast API](https://open-meteo.com/en/docs)

## Historical results

This application has no historical model metrics. Its GUI and live provider responses have yet to be runtime-verified during preparation.

## Known limitations

- The first geocoding match is used, which can be ambiguous for places with the same name.
- Requests run synchronously, and the code does not set timeouts or enforce Nominatim’s request limit.
- The public Nominatim service requires an identifying User-Agent or Referer, attribution, and a maximum of one request per second. Review the policy before distributing or automating city lookups. [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/)

## Future improvements

- Display provider attribution in the GUI and add caching, throttling, and timeouts.
- Move requests off the UI thread and offer disambiguation or a direct coordinate entry mode.

## Acknowledgements and attribution

Map data © OpenStreetMap contributors. Weather data from Open-Meteo. [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) · [Open-Meteo API documentation](https://open-meteo.com/en/docs)
