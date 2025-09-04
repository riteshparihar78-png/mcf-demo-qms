from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.http import HttpResponse
import csv

from .models import User, ShopStrength, Coach, Inspection, Defect, Attendance, Feedback
from .serializers import (
    UserSerializer, ShopStrengthSerializer, CoachSerializer,
    InspectionSerializer, DefectSerializer, AttendanceSerializer,
    FeedbackSerializer
)

DEFAULT_PERMISSION = [permissions.AllowAny]

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer
    permission_classes = DEFAULT_PERMISSION

class ShopStrengthViewSet(viewsets.ModelViewSet):
    queryset = ShopStrength.objects.all()
    serializer_class = ShopStrengthSerializer
    permission_classes = DEFAULT_PERMISSION

class CoachViewSet(viewsets.ModelViewSet):
    queryset = Coach.objects.all().order_by('-created_at')
    serializer_class = CoachSerializer
    permission_classes = DEFAULT_PERMISSION

class InspectionViewSet(viewsets.ModelViewSet):
    queryset = Inspection.objects.all().order_by('-date')
    serializer_class = InspectionSerializer
    permission_classes = DEFAULT_PERMISSION

class DefectViewSet(viewsets.ModelViewSet):
    queryset = Defect.objects.all().order_by('-created_at')
    serializer_class = DefectSerializer
    permission_classes = DEFAULT_PERMISSION

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = DEFAULT_PERMISSION

class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all().order_by('-date')
    serializer_class = FeedbackSerializer
    permission_classes = DEFAULT_PERMISSION

@api_view(['GET'])
@permission_classes(DEFAULT_PERMISSION)
def backup_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="backup.csv"'
    writer = csv.writer(response)
    writer.writerow(['S.No', 'Coach Type', 'Coach Number', 'Created At'])
    for c in Coach.objects.all().order_by('sno'):
        writer.writerow([c.sno, c.coach_type, c.coach_number, c.created_at])
    return response
