from django.shortcuts import render
from rest_framework import permissions,viewsets

from ticket_api.app.users.api import serializer
# Create your views here.

class UserListViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing user instances.
    """
    queryset = serializer.models.User.objects.all()
    serializer_class = serializer.UserSerializer
    permission_classes = [permissions.IsAuthenticated]
