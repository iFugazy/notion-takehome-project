from rest_framework import permissions


class IsTicketOwnerOrAdmin(permissions.BasePermission):
    """
    Only allow the ticket creator or admin users to update/delete a ticket.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return obj.created_by == request.user or request.user.is_staff
