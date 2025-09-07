from dashboard.models import USTopImport
from dashboard.services.base_service import fetch_with_fallback

# Reference-only URL for documentation purposes
API_URL = "https://data.europa.eu/en"

def fetch_imports_data():
    raw_data = fetch_with_fallback(
        model_class=USTopImport,
        api_url=API_URL,  # Required by function signature, not used
        field_map={
            "country": "country",
            "percentage": "percentage"
        },
        fallback_json_filename="imports_fallback.json",
        limit=10
    )

    # Filter and normalize for template consistency
    return [
        {
            "country": item.get("country"),
            "percentage": item.get("percentage")
        }
        for item in raw_data
        if item.get("country") and item.get("percentage") is not None
    ]