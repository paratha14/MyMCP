def validate_response(
    response_body: dict,
    expected_fields: list[str]
) -> dict:

    missing_fields = [
        field for field in expected_fields
        if field not in response_body
    ]

    return {
        "valid": len(missing_fields) == 0,
        "missing_fields": missing_fields
    }


def inspect_headers(headers: dict) -> dict:

    important_headers = [
        "content-type",
        "content-length",
        "cache-control",
        "server",
        "access-control-allow-origin"
    ]

    return {
        key: headers.get(key)
        for key in important_headers
        if headers.get(key) is not None
    }
