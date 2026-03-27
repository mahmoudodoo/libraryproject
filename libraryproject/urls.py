# libraryproject/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include("apps.bookmodule.urls")),   # <-- include bookmodule URLs
    path('users/', include("apps.usermodule.urls")),   # <-- include usermodule URLs (empty)
]
