# pitchhub/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pitches/', include('pitches.urls')),
    path('users/', include('users.urls')),            # your users app routes (register/profile)
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password views
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
