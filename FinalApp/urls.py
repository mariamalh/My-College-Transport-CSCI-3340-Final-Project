"""
URL configuration for FinalApp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from FinalApp.testApp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='testApp/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('profile/', views.profile, name='profile'),

    path('about/', views.about, name='about'),

    # Maps the main live transit page to the template controller view
    path('live-transit/', views.livetransit, name='livetransit'),

    # Maps the live asynchronous coordinate background data stream
    path('api/live-transit/', views.live_transit_api, name='live_transit_api'),

    path('api/campus-stops/', views.campus_stops_api, name='campus_stops_api'),

    path('api/transit-schedules/', views.transit_schedules_api, name='transit_schedules_api'),
]
    


    