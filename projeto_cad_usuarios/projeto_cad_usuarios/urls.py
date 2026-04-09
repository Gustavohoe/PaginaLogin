from django.contrib import admin
from django.urls import path, include
from app_cad_usuarios import views
urlpatterns = [
    path('auth/',include('app_cad_usuarios.urls')),
    path('',views.home,name='home'),
    path('admin/', admin.site.urls),
]
