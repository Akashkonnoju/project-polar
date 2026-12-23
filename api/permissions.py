from rest_framework.permissions import BasePermission, SAFE_METHODS

class StaffWriteOrReadOnly(BasePermission):
    """Public science information is readable, but only staff may modify it."""
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or bool(
            request.user and request.user.is_authenticated and request.user.is_staff
        )
