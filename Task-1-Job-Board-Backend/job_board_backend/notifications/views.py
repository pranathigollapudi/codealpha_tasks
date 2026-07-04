from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from employers.permissions import IsEmployer
from .models import Notification
from .serializers import NotificationSerializer

class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = (IsAuthenticated, IsEmployer)

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'employer_profile'):
            return Notification.objects.filter(employer=user.employer_profile).order_by('-created_at')
        return Notification.objects.none()


class NotificationUpdateView(generics.UpdateAPIView):
    serializer_class = NotificationSerializer
    permission_classes = (IsAuthenticated, IsEmployer)

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'employer_profile'):
            return Notification.objects.filter(employer=user.employer_profile)
        return Notification.objects.none()

    def update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return super().update(request, *args, **kwargs)
