from fastmcp import FastMCP
from service.weather import get_weather_data
mcp = FastMCP(name="My First MCP Server")

@mcp.tool
def get_weather(longitude: float, latitude: float, hourly_variables: list[str] = ["temperature_2m"])-> dict:
    """
    Get weather data for a specific location using the Open-Meteo API.

    Args:
        longitude (float): The longitude of the location.
        latitude (float): The latitude of the location.
        hourly_variables (list[str], optional): List of hourly weather variables to retrieve. Defaults to ["temperature_2m"].

    Returns:
        dict: A dictionary containing the requested weather data.
    """
    print("agent using the weather tool!")
    print(get_weather_data(longitude, latitude, hourly_variables))
    return get_weather_data(longitude, latitude, hourly_variables)

@mcp.tool
def get_coordinates(location: str, country: str = None, state: str = None) -> list[dict]:
    """
    Get the coordinates (latitude and longitude) for a given location using the Open-Meteo Geocoding API.

    Args:
        location (str): The name of the location to geocode.
        country (str, optional): The country of the location.
        state (str, optional): The state of the location.

    Returns:
        list[dict]: A list of dictionaries containing the coordinates and other information for the specified location.
    """
    print("agent using the coordinates tool!")
    from service.location_to_coords import get_coordinates as fetch_coordinates
    return fetch_coordinates(location, country, state)

@mcp.resource("resource://config")
def get_config() -> dict:
    """Provides the application's configuration."""
    return {"version": "1.0", "author": "MyTeam"}

@mcp.resource("greetings://{name}")
def personalized_greeting(name: str) -> str:
    """Generates a personalized greeting for the given name."""
    print(f"generating responses for {name}")
    return f"Hello, {name}! Welcome to the MCP server."

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
