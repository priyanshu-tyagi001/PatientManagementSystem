"""
URL configuration for patient project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from create_data import views as create_data_views
from read_data import views as read_data_views
from update_data import views as update_data_views
from delete_data import views as delete_data_views
from home import views as home_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create/',create_data_views.create,name='create'),
    path('read/',read_data_views.read,name='read'),
    path('update/',update_data_views.update,name='update'),
    path('delete/',delete_data_views.delete,name='delete'),
    path('',home_views.home,name='home'),
]
