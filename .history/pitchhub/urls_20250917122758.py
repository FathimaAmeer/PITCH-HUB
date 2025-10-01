# pitchhub/urls.py
from django.contrib import admin
from django.urls import path, include
from users import views as user_views   # ✅ import home view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', user_views.home, name='home'),  # ✅ root URL → homepage
    path('admin/', admin.site.urls),
    path('pitches/', include('pitches.urls')),
    path('users/', include('users.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
