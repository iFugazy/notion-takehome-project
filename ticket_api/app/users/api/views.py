from django.contrib.auth.models import User
from rest_framework import permissions, viewsets

from ticket_api.app.users.api.serializer import UserSerializer
from ticket_api.app.users.permissions import IsAdminOrCreateOnly


class UserListViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing user instances.
    - Anyone can create a user (registration)
    - Only admins can list, view, update, or delete users
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrCreateOnly]
