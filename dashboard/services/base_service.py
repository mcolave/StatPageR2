import requests
import json
from django.conf import settings


def fetch_api_data(api_url, timeout=10):
    """
    Fetch JSON data from an API endpoint and return it as Python objects.
    Raises an exception if the request fails or returns invalid JSON.
    """
    if not api_url:
        raise ValueError("API URL is required for fetch_api_data")

    resp = requests.get(api_url, timeout=timeout)
    resp.raise_for_status()  # Will raise HTTPError for bad responses
    return resp.json()


def fetch_with_fallback(
    model_class,
    api_url,
    field_map,
    fallback_json_filename,
    limit=None,
    timeout=5
):
    """
    Generic service function for fetching API data with DB + static fallback.

    Args:
        model_class: Django model to store cached data.
        api_url: URL of the live API endpoint.
        field_map: Dict mapping API keys -> model field names.
        fallback_json_filename: Path (relative to /static/data/) to fallback JSON.
        limit: Optional int to limit number of records saved.
        timeout: API request timeout in seconds.

    Returns:
        List of dicts representing the dataset.
    """
    try:
        # Try live API
        resp = requests.get(api_url, timeout=timeout)
        resp.raise_for_status()
        data = resp.json()

        if limit:
            data = data[:limit]

        # Clear old data and save new
        model_class.objects.all().delete()
        for item in data:
            mapped_fields = {
                model_field: item[api_key]
                for api_key, model_field in field_map.items()
                if api_key in item
            }
            model_class.objects.create(**mapped_fields)

        return data

    except Exception as e:
        print(f"[{model_class.__name__} Service] API failed: {e}")

        # Fallback 1: Cached DB data
        cached = model_class.objects.all()
        if cached.exists():
            return [
                {model_field: getattr(obj, model_field) for model_field in field_map.values()}
                for obj in cached
            ]

        # Fallback 2: Static JSON file
        try:
            with open(settings.BASE_DIR / f"dashboard/static/data/{fallback_json_filename}") as f:
                return json.load(f)
        except FileNotFoundError:
            return []