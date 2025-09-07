# dashboard/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("gdp/", views.gdp_panel, name="gdp_panel"),
    path("billboard/", views.billboard_panel, name="billboard_panel"),
    path("imports/", views.imports_panel, name="imports_panel"),
    path("world-gdp/", views.world_gdp_panel, name="world_gdp_panel"),
    path("heatmap/", views.heatmap_panel, name="heatmap_panel"),
    path("trending/", views.trending_panel, name="trending_panel"),
]