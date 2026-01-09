from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from ticket_api.app.tickets.api import views as ticket_views
from ticket_api.app.users.api import views as user_views

router = routers.DefaultRouter()
router.register(r'tickets', ticket_views.TicketListViewSet, basename='ticket')
router.register(r'users', user_views.UserListViewSet, basename='user')

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
