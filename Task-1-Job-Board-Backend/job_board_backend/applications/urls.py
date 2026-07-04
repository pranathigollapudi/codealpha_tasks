from django.urls import path
from .views import (
    JobApplicationListView, 
    JobApplicationDetailView, 
    JobApplicationStatusUpdateView
)

urlpatterns = [
    path('', JobApplicationListView.as_view(), name='application-list'),
    path('<int:pk>/', JobApplicationDetailView.as_view(), name='application-detail'),
    path('<int:pk>/status/', JobApplicationStatusUpdateView.as_view(), name='application-status-update'),
]
