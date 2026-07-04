from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count

from jobs.models import JobListing
from employers.models import EmployerProfile
from candidates.models import CandidateProfile
from applications.models import JobApplication

class DashboardReportView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        # 1. Total, active, inactive jobs
        total_jobs = JobListing.objects.count()
        active_jobs = JobListing.objects.filter(is_active=True).count()
        inactive_jobs = JobListing.objects.filter(is_active=False).count()

        # 2. Total employers and candidates
        total_employers = EmployerProfile.objects.count()
        total_candidates = CandidateProfile.objects.count()

        # 3. Total applications
        total_applications = JobApplication.objects.count()

        # 4. Applications per job (top job listings)
        jobs_query = JobListing.objects.annotate(
            application_count=Count('applications')
        ).values('id', 'title', 'application_count').order_by('-application_count')
        
        applications_per_job = list(jobs_query)

        # 5. Applications by status
        status_query = JobApplication.objects.values('status').annotate(
            count=Count('id')
        ).order_by('-count')
        
        applications_by_status = list(status_query)

        # Build final report dictionary
        report_data = {
            "jobs_summary": {
                "total": total_jobs,
                "active": active_jobs,
                "inactive": inactive_jobs
            },
            "users_summary": {
                "total_employers": total_employers,
                "total_candidates": total_candidates
            },
            "applications_summary": {
                "total_applications": total_applications,
                "applications_by_status": applications_by_status,
                "applications_per_job": applications_per_job
            }
        }

        return Response(report_data)
