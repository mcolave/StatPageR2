from django.db import models

class GDPPerCapita(models.Model):
    country = models.CharField(max_length=100)
    value = models.DecimalField(max_digits=15, decimal_places=2)
    rank = models.PositiveIntegerField()
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['rank']  # Always return in rank order

    def __str__(self):
        return f"{self.rank}. {self.country} – ${self.value}"
    
class BillboardHot10(models.Model):
    rank = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['rank']

    def __str__(self):
        return f"{self.rank}. {self.title} – {self.artist}"
    
class USTopImport(models.Model):
    country = models.CharField(max_length=100)
    percentage = models.DecimalField(max_digits=5, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-percentage']

    def __str__(self):
        return f"{self.country} – {self.percentage}%"
    
class WorldGDP(models.Model):
    country_code = models.CharField(max_length=3)  # ISO Alpha-3 code
    gdp_value = models.DecimalField(max_digits=15, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.country_code} – {self.gdp_value}"
    
class HeatmapMetric(models.Model):
    region = models.CharField(max_length=100)
    intensity = models.DecimalField(max_digits=10, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-intensity']

    def __str__(self):
        return f"{self.region} – {self.intensity}"
    
class TrendingTopic(models.Model):
    topic = models.CharField(max_length=200)
    score = models.DecimalField(max_digits=6, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-score']

    def __str__(self):
        return f"{self.topic} – {self.score}"