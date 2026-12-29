
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

# Setup Open-Meteo client
cache_session = requests_cache.CachedSession(
    ".cache", expire_after=3600
)
retry_session = retry(
    cache_session, retries=5, backoff_factor=0.2
)
openmeteo = openmeteo_requests.Client(session=retry_session)

URL = "https://api.open-meteo.com/v1/forecast"


def get_weather_data(
    latitude: float,
    longitude: float,
    hourly_variables: list[str] | None = None
):
    if hourly_variables is None:
        hourly_variables = ["temperature_2m"]

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": ",".join(hourly_variables),
    }

    responses = openmeteo.weather_api(URL, params=params)
    response = responses[0]

    hourly = response.Hourly()

    # Convert timestamps into ordinary Python strings
    dates = pd.date_range(
        start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
        end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
        freq=pd.Timedelta(seconds=hourly.Interval()),
        inclusive="left"
    )

    hourly_data = {
        "date": [d.isoformat() for d in dates],
    }

    # Extract each requested weather variable
    for index, variable in enumerate(hourly_variables):
        values = hourly.Variables(index).ValuesAsNumpy()
        hourly_data[variable] = values.tolist()

    # Return only JSON-serializable Python objects
    return {
        "coordinates": {
            "latitude": response.Latitude(),
            "longitude": response.Longitude(),
            "elevation": response.Elevation()
        },
        "timezone_offset_seconds": response.UtcOffsetSeconds(),
        "hourly": hourly_data
    }
