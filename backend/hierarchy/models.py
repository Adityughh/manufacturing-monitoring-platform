from django.db import models
from django.contrib.auth.models import User


class Organisation(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    users = models.ManyToManyField(User, related_name='organisations', blank=True)

    def __str__(self):
        return self.name


class Plant(models.Model):
    organisation = models.ForeignKey(Organisation, on_delete=models.CASCADE, related_name='plants')
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.organisation.name} > {self.name}"


class Division(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='divisions')
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.plant.name} > {self.name}"


class Line(models.Model):
    division = models.ForeignKey(Division, on_delete=models.CASCADE, related_name='lines')
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.division.name} > {self.name}"


class Asset(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('idle', 'Idle'),
        ('maintenance', 'Maintenance'),
        ('fault', 'Fault'),
    ]
    line = models.ForeignKey(Line, on_delete=models.CASCADE, related_name='assets')
    name = models.CharField(max_length=255)
    asset_type = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='idle')
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.line.name} > {self.name}"
