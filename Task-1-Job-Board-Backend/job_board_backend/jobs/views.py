from rest_framework import generics, filters, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django_filters.rest_framework import DjangoFilterBackend

from .models import JobListing
from .serializers import JobListingSerializer
from .permissions import IsJobOwnerOrReadOnly
from .filters import JobListingFilter
from employers.permissions import IsEmployer

class JobListingListCreateView(generics.ListCreateAPIView):
    serializer_class = JobListingSerializer
    
    def get_permissions(self):
        if self.request.method == 'POST':
            # Only authenticated employers can post jobs
            return [IsAuthenticated(), IsEmployer()]
        return [IsAuthenticated()]

    def get_queryset(self):
        # By default, list active jobs
        queryset = JobListing.objects.filter(is_active=True)
        # Employers might want to see all of their own jobs (both active and inactive)
        user = self.request.user
        if user.is_authenticated and user.role == 'EMPLOYER':
            # Allow employer to see their own active and inactive jobs
            if hasattr(user, 'employer_profile'):
                employer_qs = JobListing.objects.filter(employer=user.employer_profile)
                return (queryset | employer_qs).distinct()
        return queryset


class JobListingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = JobListing.objects.all()
    serializer_class = JobListingSerializer
    permission_classes = (IsAuthenticated, IsJobOwnerOrReadOnly)


class JobSearchView(generics.ListAPIView):
    queryset = JobListing.objects.filter(is_active=True)
    serializer_class = JobListingSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = (DjangoFilterBackend, filters.OrderingFilter)
    filterset_class = JobListingFilter
    ordering_fields = ['salary', 'created_at', 'experience_required', 'title']
    ordering = ['-created_at']
