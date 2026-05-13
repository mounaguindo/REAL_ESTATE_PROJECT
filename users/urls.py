from django.urls import path
from . import views


urlpatterns = [

    path(
        'choose-role/',
        views.choose_role,
        name='choose_role'
    ),

    path(
        'register/client/',
        views.register_client,
        name='register_client'
    ),

    path(
        'register/member/',
        views.register_member,
        name='register_member'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),
]