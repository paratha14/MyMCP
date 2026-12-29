import httpx
import time

def send_http_request(
        url: str,
        method: str = "GET",
        headers: dict | None = None,
        body: dict | None = None,
)-> dict:
    """
    Sends an HTTP request to the specified URL with the given method, headers, and body.

    Args:
        url (str): The URL to send the request to.
        method (str): The HTTP method to use (default is "GET").
        headers (dict | None): Optional headers to include in the request.
        body (dict | None): Optional body to include in the request."""
    start_time= time.perf_counter()

    try:
        with httpx.Client(
            timeout=10.0,
            follow_redirects=False
        ) as client:
            response = client.request(
                method=method,
                url=url,
                headers=headers,
                json=body
            )
            
            end_time = time.perf_counter()
            return {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": response.json(),
                "response_time": end_time - start_time
            }
    except Exception as e:
        end_time = time.perf_counter()
        return {
            "status_code": None,
            "headers": None,
            "body": str(e),
            "response_time": end_time - start_time
        }