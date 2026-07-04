from rest_framework import permissions

class IsCandidate(permissions.BasePermission):
    """
    Allows access only to authenticated users who have the Candidate role.
    """
    def has_permission(self, request, view):
        return (
            request.user 
            and request.user.is_authenticated 
            and getattr(request.user, 'role', None) == 'CANDIDATE'
        )
