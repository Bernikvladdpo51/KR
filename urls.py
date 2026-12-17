import os
from django.urls import path
from rooms.views import index, bookings
urlpatterns = ([path('bookings', bookings)] if
    os.getenv('ROLE') == 'registry' else [path('', index)])
