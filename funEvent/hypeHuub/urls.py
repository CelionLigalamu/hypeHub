from django.urls import path
from . import views
urlpatterns = [ 
        path('home', views.home, name='home'),
        path('create-Event', views.createEvent, name='createEvent'),
        path('events',views.readEvent,name='readEvent'),
        path('event/<int:pk>/', views.event_detail, name='event_detail'),
        path('update-one-event/<str:pk>', views.updateEvent, name='updateEvent'),
        path('delete-event/<str:pk>', views.deleteEvent, name='deleteEvent'),
    
    ]
    