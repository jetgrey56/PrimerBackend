from django.contrib import admin
from django.urls import path
from firstApp.views import display
from firstApp.views import displayDatetime


urlpatterns = [
    path('admin/', admin.site.urls),
    path("hola/", display),
    path("ahora/", displayDatetime),
]