from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.public_site.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('web-admin/', include('apps.web_admin.urls')),
]