from django.urls import path
from .views import JobListingListCreateView, JobListingDetailView, JobSearchView
from applications.views import ApplyJobView

urlpatterns = [
    path('', JobListingListCreateView.as_view(), name='job-list-create'),
    path('search/', JobSearchView.as_view(), name='job-search'),
    path('<int:pk>/', JobListingDetailView.as_view(), name='job-detail'),
    path('<int:id>/apply/', ApplyJobView.as_view(), name='job-apply'),
]

