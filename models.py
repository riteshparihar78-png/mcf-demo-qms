from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Custom User with role-based access"""
    ROLE_CHOICES = [
        ('RITES_ADMIN', 'RITES Admin'),
        ('RITES_QM', 'RITES Quality Manager'),
        ('MCF_ADMIN', 'MCF Admin'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='RITES_QM')

    def __str__(self):
        return f"{self.username} ({self.role})"

class ShopStrength(models.Model):
    """Daily shop strength"""
    shop = models.CharField(max_length=100)
    date = models.DateField()
    present = models.PositiveIntegerField(default=0)
    absent = models.PositiveIntegerField(default=0)
    percent = models.FloatField(help_text='Attendance percentage')

    class Meta:
        unique_together = ('shop', 'date')
        ordering = ['-date', 'shop']

    def __str__(self):
        total = self.present + self.absent
        return f"{self.shop} - {self.date}: {self.present}/{total}"

class Coach(models.Model):
    """Coach master"""
    sno = models.PositiveIntegerField(unique=True)
    coach_type = models.CharField(max_length=50)
    coach_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.coach_type} {self.coach_number}"

class Inspection(models.Model):
    """Inspection record"""
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE, related_name='inspections')
    date = models.DateTimeField(auto_now_add=True)
    shop = models.CharField(max_length=100)
    inspector = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=30, default='Open')

    def __str__(self):
        return f"Inspection {self.id} - {self.shop} - {self.coach}"

class Defect(models.Model):
    """Defects found against an inspection"""
    inspection = models.ForeignKey(Inspection, on_delete=models.CASCADE, related_name='defects')
    description = models.TextField()
    severity = models.CharField(max_length=20, default='Minor')
    resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Defect {self.id} - {self.severity} - {'Resolved' if self.resolved else 'Open'}"

class Attendance(models.Model):
    """Attendance record by shop/date"""
    shop = models.CharField(max_length=100)
    date = models.DateField()
    present = models.PositiveIntegerField(default=0)
    absent = models.PositiveIntegerField(default=0)
    percent = models.FloatField()

    class Meta:
        unique_together = ('shop', 'date')
        ordering = ['-date', 'shop']

    def __str__(self):
        total = self.present + self.absent
        return f"{self.shop} - {self.date}: {self.present}/{total}"

class Feedback(models.Model):
    """User feedback system"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    feedback_type = models.CharField(max_length=50)
    text = models.TextField()

    def __str__(self):
        return f"Feedback by {self.user} on {self.date:%Y-%m-%d}"
