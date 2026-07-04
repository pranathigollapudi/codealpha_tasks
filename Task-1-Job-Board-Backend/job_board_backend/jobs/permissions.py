from rest_framework import permissions

class IsJobOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of a job listing to edit or delete it.
    """
    def has_object_permission(self, request, view, obj):
        # Read-only actions are permitted
        if request.method in permissions.SAFE_METHODS:
            return True
            
        # Write operations are only allowed for the employer who posted the job
        return (
            request.user 
            and request.user.is_authenticated 
            and hasattr(request.user, 'employer_profile') 
            and obj.employer == request.user.employer_profile
        )
