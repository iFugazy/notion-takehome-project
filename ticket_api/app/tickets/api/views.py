from rest_framework import permissions, viewsets

from ticket_api.app.tickets.api import serializers
from ticket_api.app.tickets.permissions import IsTicketOwnerOrAdmin


class TicketListViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing ticket instances.
    """
    queryset = serializers.models.Ticket.objects.all()
    serializer_class = serializers.TicketSerializer
    permission_classes = [permissions.IsAuthenticated, IsTicketOwnerOrAdmin]