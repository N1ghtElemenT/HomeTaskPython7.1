from django.urls import path

from . import views
urlpatterns = [
    path('', views.song_lyric),
    path('fr/', views.song_lyric, {'language': 'fr'}),
    path('de/', views.song_lyric, {'language': 'de'}),
    path('es/', views.song_lyric, {'language': 'es'}),
    path('home/', views.home),
    path('contacts/', views.contacts),
    path('about/<int:id>/', views.about),
    path('day/', views.day),
    path('quote/', views.quote),
    path('register/', views.register),
    path('current-datetime/', views.current_datetime),
    path('multiplication-table/', views.multiplication_table),
    path('programmer-day/', views.programmer_day),
    path("delete/<int:post_id>/", views.delete_post),
]