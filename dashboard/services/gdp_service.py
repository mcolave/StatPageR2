from dashboard.models import GDPPerCapita
from dashboard.services.base_service import fetch_api_data, fetch_with_fallback

# API_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&page=1"
API_URL = 'https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&per_page=800&date=2024'

def fetch_gdp_data():
    try:
        api_data = fetch_api_data(API_URL)
        cleaned = []

        if isinstance(api_data, list) and len(api_data) > 1 and isinstance(api_data[1], list):
            for rec in api_data[1]:
                val = rec.get("value")
                iso = rec.get("countryiso3code")
                if val is not None and iso and iso.isalpha() and len(iso) == 3 and iso.upper() not in ["AFE", "EAS", "WLD"]:
                    cleaned.append({
                        "country": rec["country"]["value"],
                        "value": float(val)
                    })

        if not cleaned:
            raise ValueError("No valid GDP data found")

        cleaned.sort(key=lambda x: x["value"], reverse=True)
        for i, item in enumerate(cleaned, start=1):
            item["rank"] = i

        GDPPerCapita.objects.all().delete()
        for item in cleaned[:10]:
            GDPPerCapita.objects.create(**item)

        return cleaned[:10]

    except Exception as e:
        print(f"[GDPPerCapita Service] API failed or returned no data: {e}")
        fallback = fetch_with_fallback(
            model_class=GDPPerCapita,
            api_url=API_URL,
            field_map={"rank": "rank", "country": "country", "value": "value"},
            fallback_json_filename="gdp_fallback.json",
            limit=5
        )

        # Defensive filtering to avoid NULL constraint errors
        valid_fallback = [
            item for item in fallback
            if item.get("rank") and item.get("country") and item.get("value") is not None
        ]

        GDPPerCapita.objects.all().delete()
        for item in valid_fallback:
            GDPPerCapita.objects.create(**item)

        return valid_fallback