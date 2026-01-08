from rest_framework import serializers

from ticket_api.app.tickets import models

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Ticket
        fields = '__all__'