# dashboard/views.py
from django.shortcuts import render
from dashboard.services.gdp_service import fetch_gdp_data
from dashboard.services.billboard_service import fetch_billboard_data
from dashboard.services.imports_service import fetch_imports_data
from dashboard.services.world_gdp_service import fetch_world_gdp
from dashboard.services.heatmap_service import fetch_heatmap_data
from dashboard.services.trending_service import fetch_trending_topics

def home(request):
    context = {
        "gdp_data": fetch_gdp_data(),               # API-first
        "billboard_data": fetch_billboard_data(),   # API-first
        "imports_data": fetch_imports_data(),       # API-first
        "world_gdp_data": fetch_world_gdp(),        # API-first
        "heatmap_data": fetch_heatmap_data(),       # API-first
        "trending_data": fetch_trending_topics()    # API-first
    }
    return render(request, "dashboard/home.html", context)


def gdp_panel(request):
    gdp_data = fetch_gdp_data()
    return render(request, "dashboard/gdp_panel.html", {"gdp_data": gdp_data})

def billboard_panel(request):
    songs = fetch_billboard_data()
    return render(request, "dashboard/billboard_panel.html", {"songs": songs})

def imports_panel(request):
    imports_data = fetch_imports_data()
    labels = [item["country"] for item in imports_data]
    values = [float(item["percentage"]) for item in imports_data]
    return render(request, "dashboard/imports_panel.html", {
        "labels": labels,
        "values": values,
        "imports_data": imports_data
    })


# def world_gdp_panel(request):
#     gdp_map_data = fetch_world_gdp()
#     # Prepare data for the map library
#     map_data = [
#         [item["country_code"], item["gdp_value"]]
#         for item in gdp_map_data
#     ]
#     return render(request, "dashboard/world_gdp_panel.html", {
#         "map_data": map_data,
#         "gdp_map_data": gdp_map_data
#     })

# def world_gdp_panel(request):
#     gdp_map_data = fetch_world_gdp()

#     # Filter only valid ISO 3166-1 alpha-3 country codes (e.g., 'US', 'CN', 'DE')
#     map_data = [
#         [item["country_code"], item["gdp_value"]]
#         for item in gdp_map_data
#         if item.get("country_code") and item.get("gdp_value") is not None
#         and item["country_code"].isalpha()
#         and len(item["country_code"]) == 3
#         and item["country_code"].isupper()
#     ]

#     return render(request, "dashboard/world_gdp_panel.html", {
#         "map_data": map_data,
#         "gdp_map_data": gdp_map_data
#     })

import pycountry

def world_gdp_panel(request):
    gdp_map_data = fetch_world_gdp()

    map_data = []
    for item in gdp_map_data:
        code3 = item.get("country_code")
        gdp = item.get("gdp_value")
        if code3 and gdp:
            try:
                country = pycountry.countries.get(alpha_3=code3)
                code2 = country.alpha_2.lower()  # 🔥 lowercase for hc-key
                map_data.append([code2, gdp])
            except:
                continue

    return render(request, "dashboard/world_gdp_panel.html", {
        "map_data": map_data,
        "gdp_map_data": gdp_map_data
    })


def heatmap_panel(request):
    heatmap_data = fetch_heatmap_data()
    # Prepare data for the chart library
    labels = [item["region"] for item in heatmap_data]
    values = [item["intensity"] for item in heatmap_data]
    return render(request, "dashboard/heatmap_panel.html", {
        "labels": labels,
        "values": values,
        "heatmap_data": heatmap_data
    })

def trending_panel(request):
    trending_data = fetch_trending_topics()
    topics = [item["topic"] for item in trending_data]
    scores = [item["score"] for item in trending_data]
    return render(request, "dashboard/trending_panel.html", {
        "topics": topics,
        "scores": scores,
        "trending_data": trending_data
    })