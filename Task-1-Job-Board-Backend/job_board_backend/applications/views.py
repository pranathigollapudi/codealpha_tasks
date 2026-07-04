from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from jobs.models import JobListing
from .models import JobApplication
from .serializers import JobApplicationSerializer, JobApplicationStatusUpdateSerializer
from .permissions import IsApplicationOwnerOrJobOwner, IsJobPosterOnly
from candidates.permissions import IsCandidate

class ApplyJobView(generics.CreateAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = (IsAuthenticated, IsCandidate)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        job_id = self.kwargs.get('id')
        job = get_object_or_404(JobListing, id=job_id)
        context['job'] = job
        return context

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = serializer.save()
        return Response(
            JobApplicationSerializer(application).data,
            status=status.HTTP_201_CREATED
        )


class JobApplicationListView(generics.ListAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        
        # Candidate sees only their own applications
        if getattr(user, 'role', None) == 'CANDIDATE':
            if hasattr(user, 'candidate_profile'):
                return JobApplication.objects.filter(candidate=user.candidate_profile)
            return JobApplication.objects.none()
            
        # Employer sees applications for all their posted jobs
        elif getattr(user, 'role', None) == 'EMPLOYER':
            if hasattr(user, 'employer_profile'):
                return JobApplication.objects.filter(job__employer=user.employer_profile)
            return JobApplication.objects.none()
            
        # Admin / Staff sees all applications
        elif user.is_staff or getattr(user, 'role', None) == 'ADMIN':
            return JobApplication.objects.all()
            
        return JobApplication.objects.none()


class JobApplicationDetailView(generics.RetrieveAPIView):
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer
    permission_classes = (IsAuthenticated, IsApplicationOwnerOrJobOwner)


class JobApplicationStatusUpdateView(generics.UpdateAPIView):
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationStatusUpdateSerializer
    permission_classes = (IsAuthenticated, IsJobPosterOnly)

    def update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return super().update(request, *args, **kwargs)
