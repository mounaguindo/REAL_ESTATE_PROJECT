from django.urls import path
from . import views


urlpatterns = [

    path('', views.landing_page, name='landing_page'),

    path('properties/', views.home, name='home'),

    path(
        'property/<int:id>/',
        views.property_detail,
        name='property_detail'
    ),

    path(
        'create/',
        views.create_property,
        name='create_property'
    ),
    
    path(
    'delete/<int:id>/',
    views.delete_property,
    name='delete_property'
    ),
]