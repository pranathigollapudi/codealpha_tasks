from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import CandidateProfile
from .serializers import CandidateProfileSerializer
from .permissions import IsCandidate

class CandidateProfileView(generics.RetrieveUpdateDestroyAPIView, generics.CreateAPIView):
    serializer_class = CandidateProfileSerializer
    permission_classes = (IsAuthenticated, IsCandidate)

    def get_object(self):
        try:
            return self.request.user.candidate_profile
        except CandidateProfile.DoesNotExist:
            return None

    def get(self, request, *args, **kwargs):
        profile = self.get_object()
        if not profile:
            return Response({"detail": "Profile not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        profile = self.get_object()
        if profile:
            return Response({"detail": "Profile already exists."}, status=status.HTTP_400_BAD_REQUEST)
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        profile = self.get_object()
        if not profile:
            return Response({"detail": "Profile not found."}, status=status.HTTP_404_NOT_FOUND)
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        profile = self.get_object()
        if not profile:
            return Response({"detail": "Profile not found."}, status=status.HTTP_404_NOT_FOUND)
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        profile = self.get_object()
        if not profile:
            return Response({"detail": "Profile not found."}, status=status.HTTP_404_NOT_FOUND)
        return self.destroy(request, *args, **kwargs)
