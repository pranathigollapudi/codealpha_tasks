from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from candidates.permissions import IsCandidate
from .models import Resume
from .serializers import ResumeSerializer
from candidates.models import CandidateProfile

class ResumeUploadView(generics.CreateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = (IsAuthenticated, IsCandidate)


class ResumeDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = ResumeSerializer
    permission_classes = (IsAuthenticated, IsCandidate)

    def get_object(self):
        try:
            candidate = self.request.user.candidate_profile
            return Resume.objects.get(candidate=candidate)
        except (CandidateProfile.DoesNotExist, Resume.DoesNotExist):
            return None

    def get(self, request, *args, **kwargs):
        resume = self.get_object()
        if not resume:
            return Response({"detail": "Resume not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(resume)
        return Response(serializer.data)

    def delete(self, request, *args, **kwargs):
        resume = self.get_object()
        if not resume:
            return Response({"detail": "Resume not found."}, status=status.HTTP_404_NOT_FOUND)
        if resume.resume_file:
            resume.resume_file.delete(save=False)
        resume.delete()
        return Response({"detail": "Resume deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
