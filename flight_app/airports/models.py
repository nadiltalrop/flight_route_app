# DJANGO IMPORTS
from django.db import models

# Create your models here.
class Airport(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=3, unique=True)

    class Meta:
        verbose_name = "Airport"
        verbose_name_plural = "Airports"
    def __str__(self):
        return f"{self.name} ({self.code})"
    

class AirportRoute(models.Model):
    POSITION_CHOICES = (
        ('left', 'Left'),
        ('right', 'Right'),
    )
    parent = models.ForeignKey(
        Airport,
        related_name='parent_routes',
        on_delete=models.CASCADE
    )
    child = models.ForeignKey(
        Airport,
        related_name='child_routes',
        on_delete=models.CASCADE
    )
    position = models.CharField(max_length=5, choices=POSITION_CHOICES)
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    class Meta:
        unique_together = ('parent', 'position')  # Only one left & one right   
        verbose_name = "Airport Route"
        verbose_name_plural = "Airport Routes"

    def __str__(self):
        return f"{self.parent} -> {self.child} ({self.position})"