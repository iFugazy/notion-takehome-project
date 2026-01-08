from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from ticket_api.app.tickets.api import views

router = routers.DefaultRouter()
router.register(r'tickets', views.TicketListViewSet, basename='ticket')

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
