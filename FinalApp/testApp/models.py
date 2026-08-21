from django.db import models

#back end for the live-transit webpage

class TransitOption(models.Model):
    # e.g., "Shuttle Bus", "Electric Scooter", "Campus Cruiser Night Van"
    name = models.CharField(max_length=50)
    icon_type = models.CharField(max_length=20, default='bus') 

    def __str__(self):
        return self.name

class LiveVehicle(models.Model):
    transit_option = models.ForeignKey(TransitOption, on_delete=models.CASCADE)
    vehicle_number = models.CharField(max_length=10, unique=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    heading = models.IntegerField(help_text="Direction in degrees (0-359)", default=0)
    last_updated = models.DateTimeField(auto_now=True)
    status_message = models.CharField(max_length=100, default="On Route")

    def __str__(self):
        return f"{self.transit_option.name} #{self.vehicle_number}"

class FixedTransitStop(models.Model):
    # Differentiates categories: 'VOLT', 'Vaquero Express', 'Valley Metro', 'E-Scooter Hub'
    TRANSIT_TYPES = [
        ('volt', 'VOLT Cart Stop'),
        ('vaquero', 'Vaquero Express Shuttle Stop'),
        ('valleymetro', 'Valley Metro Bus Stop'),
        ('scooter', 'E-Scooter Parking Zone'),
        ('metro', 'Metro Express Orange Line Stop'),
    ]

    name = models.CharField(max_length=150, help_text="e.g., Edinburg Visitor Center Loop")
    transit_type = models.CharField(max_length=20, choices=TRANSIT_TYPES)
    latitude = models.FloatField()
    longitude = models.FloatField()
    schedule_description = models.TextField(blank=True, help_text="e.g., Arrives every 15 minutes past the hour.")

    def __str__(self):
        return f"{self.get_transit_type_display()} - {self.name}"

class TransitAgency(models.Model):
    agency_name = models.CharField(max_length=100)

class TransitRoute(models.Model):
    agency = models.ForeignKey(TransitAgency, on_delete=models.CASCADE, null=True, blank=True)
    route_name = models.CharField(max_length=100)
    frequency_minutes = models.IntegerField(null=True, blank=True)

class RouteStop(models.Model):
    route = models.ForeignKey(TransitRoute, on_delete=models.CASCADE)
    stop_name = models.CharField(max_length=100)
    stop_order = models.IntegerField()

class RouteSchedule(models.Model):
    stop = models.ForeignKey(RouteStop, on_delete=models.CASCADE)
    day_of_week = models.CharField(max_length=20)
    departure_time = models.TimeField()
