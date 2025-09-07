from dashboard.models import TrendingTopic
from dashboard.services.base_service import fetch_with_fallback

API_URL = "https://example.com/api/trending"  # Replace with real API

def fetch_trending_topics():
    raw_data = fetch_with_fallback(
        model_class=TrendingTopic,
        api_url=API_URL,
        field_map={
            "topic": "topic",
            "score": "score"
        },
        fallback_json_filename="trending_fallback.json"
    )

    # Normalise keys for template consistency
    return [
        {
            "topic": item.get("topic"),
            "score": float(item.get("score"))
        }
        for item in raw_data
    ]