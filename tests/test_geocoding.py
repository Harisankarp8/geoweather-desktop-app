import unittest
from unittest.mock import Mock, patch

from geocoding import CityGeocoder, USER_AGENT


def response(payload, status=200):
    return Mock(status_code=status, json=Mock(return_value=payload))


class GeocoderTests(unittest.TestCase):
    def setUp(self):
        self.url = "https://geocoding.example.invalid/search"
        self.client = CityGeocoder(self.url)

    @patch("geocoding.requests.get")
    def test_configured_endpoint_and_identifying_user_agent(self, get):
        get.return_value = response([{"lat": "1", "lon": "2"}])
        self.assertEqual(self.client.lookup("Example City"), (1, 2))
        get.assert_called_once_with(
            self.url, params={"q": "Example City", "format": "json", "limit": 1},
            headers={"User-Agent": USER_AGENT}, timeout=10, allow_redirects=False,
        )

    @patch("geocoding.requests.get")
    def test_normalized_city_is_cached(self, get):
        get.return_value = response([{"lat": "1", "lon": "2"}])
        self.client.lookup("Example City")
        self.assertEqual(self.client.lookup("  EXAMPLE   city  "), (1, 2))
        self.assertEqual(get.call_count, 1)

    @patch("geocoding.requests.get")
    def test_empty_result_is_cached_and_blank_does_not_send(self, get):
        get.return_value = response([])
        self.assertIsNone(self.client.lookup("   "))
        self.assertIsNone(self.client.lookup("Example City"))
        self.assertIsNone(self.client.lookup("example city"))
        self.assertEqual(get.call_count, 1)

    @patch("geocoding.requests.get", return_value=response([]))
    def test_uncached_requests_spaced_by_at_least_one_second(self, get):
        clock = [0.0]
        starts = []

        def sleep(seconds):
            clock[0] += seconds

        def record(*args, **kwargs):
            starts.append(clock[0])
            return response([])

        get.side_effect = record
        with patch("geocoding.monotonic", side_effect=lambda: clock[0]), patch(
            "geocoding.sleep", side_effect=sleep
        ):
            self.client.lookup("First Place")
            clock[0] += 0.25
            self.client.lookup("Second Place")
            self.client.lookup("Third Place")
        self.assertEqual(starts, [0.0, 1.0, 2.0])

    @patch("geocoding.requests.get")
    def test_invalid_coordinates_are_rejected(self, get):
        get.return_value = response([{"lat": "91", "lon": "0"}])
        with self.assertRaisesRegex(ValueError, "valid response"):
            self.client.lookup("Example City")

    @patch("geocoding.sleep")
    @patch("geocoding.requests.get")
    def test_http_error_not_cached_and_next_attempt_throttled(self, get, sleep):
        get.side_effect = [response([], 429), response([])]
        with self.assertRaisesRegex(ValueError, "valid response"):
            self.client.lookup("Example City")
        self.assertIsNone(self.client.lookup("Example City"))
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once()

    def test_endpoint_must_be_explicit_and_https(self):
        for invalid in (None, "http://geocoding.example.invalid", self.url + "?q=example"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                CityGeocoder(invalid)
