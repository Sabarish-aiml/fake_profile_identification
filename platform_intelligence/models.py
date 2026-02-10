from django.db import models
from detection_app.models import Detection

class PlatformDetection(models.Model):
    """Store per-platform detection results"""
    
    PLATFORM_CHOICES = [
        ('instagram', 'Instagram'),
        ('facebook', 'Facebook'),
        ('twitter', 'Twitter/X'),
    ]
    
    detection = models.ForeignKey(Detection, on_delete=models.CASCADE, related_name='platform_results')
    platform_name = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    username_variant = models.CharField(max_length=100, null=True, blank=True)
    found = models.BooleanField(default=False)
    risk_score = models.FloatField(default=0)
    label = models.CharField(max_length=20)  # GENUINE, SUSPICIOUS, FAKE, NOT_FOUND
    metadata = models.JSONField(default=dict)  # Store profile_data
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['platform_name']
    
    def __str__(self):
        return f"{self.platform_name} - {self.username_variant or 'Not Found'}"
    
    def get_risk_color(self):
        """Return color class based on risk label"""
        color_map = {
            'GENUINE': 'success',
            'SUSPICIOUS': 'warning',
            'FAKE': 'danger',
            'NOT_FOUND': 'muted',
        }
        return color_map.get(self.label, 'muted')
