import requests
from dotenv import load_dotenv
import os

load_dotenv()

URL= os.getenv("OPENMETEO_GEOCODING_URL")

def get_coordinates(location: str, country: str = None, state: str = None):
    """
    Get the coordinates (latitude and longitude) for a given location using the Open-Meteo Geocoding API.

    Args:
        location (str): The name of the location to geocode.
        country (str, optional): The country of the location.
        state (str, optional): The state of the location."""

    params = {"name": location}
    if country:
        params["country"] = country
    if state:
        params["state"] = state

    response = requests.get(URL, params=params)
    if response.status_code == 200:
        print(f"Successfully retrieved coordinates for {location}")
        data = response.json()
    else:
        print(f"Failed to retrieve coordinates for {location}. Status code: {response.status_code}")

    location_coords=[]
    for i in data["results"]:
        location_coords.append({
            "name": i["name"],
            "latitude": i["latitude"],
            "longitude": i["longitude"],
            "elevation": i["elevation"],
        })
        break
    return location_coords
    print(f"Coordinates for {location}: {location_coords}")


    

if __name__ == "__main__":
    # Example usage
    location = "Lucknow"
    country = "India"
    state = "Uttar Pradesh"
    get_coordinates(location, country=country, state=state)