from dashboard.models import WorldGDP
from dashboard.services.base_service import fetch_api_data, fetch_with_fallback

API_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&date=2023&per_page=300"

def fetch_world_gdp():
    try:
        api_data = fetch_api_data(API_URL)

        if not isinstance(api_data, list) or len(api_data) < 2 or not isinstance(api_data[1], list):
            raise ValueError("Unexpected World Bank API format")

        cleaned = []
        for rec in api_data[1]:
            val = rec.get("value")
            iso = rec.get("countryiso3code")

            # Filter only real countries (exclude aggregates like 'WLD', 'ARB', etc.)
            if (
                val is not None and
                iso and
                iso.isalpha() and
                len(iso) == 3 and
                iso.isupper() and
                rec.get("country", {}).get("region", {}).get("id") != "Aggregates"
            ):
                cleaned.append({
                    "country_code": iso,
                    "gdp_value": float(val)
                })

        if not cleaned:
            raise ValueError("No valid GDP entries found")

        WorldGDP.objects.all().delete()
        for entry in cleaned:
            WorldGDP.objects.create(**entry)

        return cleaned

    except Exception as e:
        print(f"[WorldGDP Service] API failed or returned no data: {e}")
        fallback = fetch_with_fallback(
            model_class=WorldGDP,
            api_url=API_URL,
            field_map={"country_code": "country_code", "gdp": "gdp_value"},
            fallback_json_filename="world_gdp_fallback.json"
        )

        return [
            {
                "country_code": item.get("country_code"),
                "gdp_value": float(item.get("gdp_value") or item.get("gdp"))
            }
            for item in fallback
            if item.get("country_code") and (item.get("gdp_value") or item.get("gdp")) is not None
        ]