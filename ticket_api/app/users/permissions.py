from rest_framework import permissions


class IsAdminOrCreateOnly(permissions.BasePermission):
    """
    - Anyone authenticated can create a user (POST)
    - Only admins can list, view, update, or delete users
    """

    def has_permission(self, request, view):
        if request.method == 'POST':
            return True

        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff
