from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('compare/', views.compare_cities, name='compare'),
    path('add-favorite/<str:city>/', views.add_favorite, name='add_favorite'),
    path('remove-favorite/<str:city>/', views.remove_favorite, name='remove_favorite'),
    path('api/favorites/', views.get_favorites_json, name='get_favorites'),
    path('api/history/', views.get_history_json, name='get_history'),
    path('clear-history/', views.clear_history, name='clear_history'),
]