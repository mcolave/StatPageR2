from dashboard.models import HeatmapMetric
from dashboard.services.base_service import fetch_with_fallback

API_URL = "https://example.com/api/heatmap"  # Replace with real API

def fetch_heatmap_data():
    raw_data = fetch_with_fallback(
        model_class=HeatmapMetric,
        api_url=API_URL,
        field_map={
            "region": "region",
            "intensity": "intensity"
        },
        fallback_json_filename="heatmap_fallback.json"
    )

    # Normalise keys for template consistency
    return [
        {
            "region": item.get("region"),
            "intensity": float(item.get("intensity"))
        }
        for item in raw_data
    ]