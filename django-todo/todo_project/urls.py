from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('todos.urls')),      # <-- serve todos at root
    path('todos/', include('todos.urls')),# optional: keep the /todos/ path too
]