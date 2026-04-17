from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_create, name='event_create'), #calling index.html
    path('events/', views.event_list, name='event_list'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('category/', views.category_list, name='category_list'),
    path('category/<int:category_id>/', views.category_events, name='category_events'),
]
