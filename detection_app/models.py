from django.db import models
from django.contrib.auth.models import User

class Detection(models.Model):
    """Model to store profile detection results"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='detections')
    username = models.CharField(max_length=100)
    result = models.CharField(max_length=20)  # 'fake' or 'genuine' or 'suspicious'
    confidence = models.FloatField()  # Confidence percentage (0-100)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    # Multi-platform fields
    is_multi_platform = models.BooleanField(default=False)
    overall_risk_score = models.FloatField(default=0)
    platform_data = models.JSONField(default=dict, blank=True)  # Store aggregated platform results
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.username} - {self.result} ({self.confidence}%)"
    
    def get_result_color(self):
        """Return color class based on result"""
        return 'success' if self.result == 'genuine' else 'danger'
