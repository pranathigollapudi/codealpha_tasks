from rest_framework import permissions

class IsApplicationOwnerOrJobOwner(permissions.BasePermission):
    """
    Allows read access to either the candidate who applied or the employer who posted the job.
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        # If user is the candidate who created the application
        if hasattr(user, 'candidate_profile') and obj.candidate == user.candidate_profile:
            return True

        # If user is the employer who created the job listing
        if hasattr(user, 'employer_profile') and obj.job.employer == user.employer_profile:
            return True

        return False


class IsJobPosterOnly(permissions.BasePermission):
    """
    Allows status update access only to the employer who posted the job.
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        return (
            user 
            and user.is_authenticated 
            and hasattr(user, 'employer_profile') 
            and obj.job.employer == user.employer_profile
        )
