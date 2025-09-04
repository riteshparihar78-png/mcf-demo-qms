from django.contrib import admin
from .models import User, ShopStrength, Coach, Inspection, Defect, Attendance, Feedback

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'role', 'email', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email')

@admin.register(ShopStrength)
class ShopStrengthAdmin(admin.ModelAdmin):
    list_display = ('shop', 'date', 'present', 'absent', 'percent')
    list_filter = ('shop', 'date')

@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ('sno', 'coach_type', 'coach_number', 'created_at')
    search_fields = ('coach_number', 'coach_type')

@admin.register(Inspection)
class InspectionAdmin(admin.ModelAdmin):
    list_display = ('id', 'coach', 'shop', 'date', 'status')
    list_filter = ('shop', 'status')

@admin.register(Defect)
class DefectAdmin(admin.ModelAdmin):
    list_display = ('id', 'inspection', 'severity', 'resolved', 'created_at')
    list_filter = ('severity', 'resolved')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('shop', 'date', 'present', 'absent', 'percent')
    list_filter = ('shop', 'date')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'feedback_type', 'date')
    list_filter = ('feedback_type',)
