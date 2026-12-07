"""City lookup through a configured Nominatim-compatible HTTPS endpoint."""

import math
from threading import Lock
from time import monotonic, sleep
from urllib.parse import urlsplit

import requests

USER_AGENT = "Harisankarp8-GeoWeather/1.1"


class CityGeocoder:
    """Cache successful and empty lookups for the session; serialize requests."""

    def __init__(self, endpoint):
        url = urlsplit(endpoint or "")
        if (url.scheme != "https" or not url.hostname or url.username is not None
                or url.password is not None or url.query or url.fragment):
            raise ValueError("Set GEOWEATHER_GEOCODING_URL to a trusted HTTPS search endpoint.")
        self.endpoint = endpoint
        self._cache = {}
        self._last_request = None
        self._lock = Lock()

    def lookup(self, city):
        query = " ".join(city.split())
        if not query:
            return None
        key = query.casefold()
        with self._lock:
            if key in self._cache:
                return self._cache[key]
            if self._last_request is not None:
                remaining = 1.0 - (monotonic() - self._last_request)
                if remaining > 0:
                    sleep(remaining)
            self._last_request = monotonic()
            try:
                response = requests.get(
                    self.endpoint, params={"q": query, "format": "json", "limit": 1},
                    headers={"User-Agent": USER_AGENT}, timeout=10,
                    allow_redirects=False,
                )
                if response.status_code != 200:
                    raise ValueError("The geocoding provider did not return a successful response.")
                results = response.json()
                if not isinstance(results, list):
                    raise ValueError("Unexpected geocoding response.")
                point = None
                if results:
                    lat = float(results[0]["lat"])
                    lon = float(results[0]["lon"])
                    if not (math.isfinite(lat) and math.isfinite(lon)
                            and abs(lat) <= 90 and abs(lon) <= 180):
                        raise ValueError("Invalid geocoding coordinates.")
                    point = (lat, lon)
            except (requests.RequestException, ValueError, KeyError, TypeError) as error:
                raise ValueError("Could not get a valid response from the geocoding provider.") from error
            self._cache[key] = point
            return point
