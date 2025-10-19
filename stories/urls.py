from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create_story, name='create_story'),
    path('view/<int:story_id>/', views.view_story, name='view_story'),
]