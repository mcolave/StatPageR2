from dashboard.models import BillboardHot10
from dashboard.services.base_service import fetch_api_data, fetch_with_fallback

API_URL = "https://billboard-api-two.vercel.app/charts/hot-100"

def fetch_billboard_data():
    try:
        api_data = fetch_api_data(API_URL)

        if not isinstance(api_data, list):
            raise ValueError("Unexpected Billboard API format")

        cleaned = []
        for i, item in enumerate(api_data[:10]):
            title = item.get("title")
            artist = item.get("artist")
            if title and artist:
                cleaned.append({
                    "rank": i + 1,
                    "title": title,
                    "artist": artist
                })

        if not cleaned:
            raise ValueError("No valid Billboard entries found")

        BillboardHot10.objects.all().delete()
        for entry in cleaned:
            BillboardHot10.objects.create(**entry)

        return cleaned

    except Exception as e:
        print(f"[BillboardHot10 Service] API failed or returned no data: {e}")
        fallback = fetch_with_fallback(
            model_class=BillboardHot10,
            api_url=API_URL,
            field_map={"rank": "rank", "title": "title", "artist": "artist"},
            fallback_json_filename="billboard_fallback.json",
            limit=10
        )

        # Validate and assign rank manually
       