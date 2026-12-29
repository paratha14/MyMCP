
import json

from fastmcp import FastMCP

from services.requests import send_http_request
from services.validation import validate_response, inspect_headers

mcp = FastMCP("API Tester")

@mcp.tool()
def api_request(
    url: str,
    method: str = "GET",
    headers: dict | None = None,
    body: dict | None = None
) -> dict:
    """Send an HTTP request and inspect its response."""
    print(f"Sending {method} request to {url}")
    return send_http_request(url, method, headers, body)


@mcp.tool()
def check_response_fields(
    response_body: dict,
    expected_fields: list[str]
) -> dict:
    """Check whether expected fields exist in a JSON response."""
    print(f"Checking response fields for {response_body}")
    return validate_response(response_body, expected_fields)


@mcp.tool()
def get_response_headers(headers: dict) -> dict:
    """Extract important HTTP response headers."""
    print(f"Extracting headers for {headers}")
    return inspect_headers(headers)

@mcp.resource("config://app")
def get_app_config() -> str:
    """Provides the current application configuration."""
    print("Fetching application configuration.")
    return json.dumps({"env": "production", "version": "2.1"})

@mcp.resource("users://{user_id}/profile")
def get_user_profile(user_id: str) -> str:
    """Fetches a read-only user profile by ID."""
    print(f"Fetching profile for user {user_id}.")
    return json.dumps({"id": user_id, "role": "admin"})

if __name__ == "__main__":
    mcp.run(transport="streamable-http")