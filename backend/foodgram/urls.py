from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('users.urls')),
    path('api/', include('djoser.urls.jwt')),
    path('api/', include('recipes.urls')),
]
