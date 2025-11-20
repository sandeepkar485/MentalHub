# mentalhub/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),                # home and public pages
    path('accounts/', include('accounts.urls')),   # auth + profiles
    path('counseling/', include('counseling.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
