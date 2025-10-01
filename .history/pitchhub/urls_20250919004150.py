# pitchhub/urls.py
from django.contrib import admin
from django.urls import path, include
from users import views as user_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # root URL -> site homepage
    path('', user_views.home, name='home'),

    path('admin/', admin.site.urls),

    # app routes
    path('pitches/', include('pitches.urls')),
    path('users/', include('users.urls')),            # register/profile under /users/
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password views
]

# serve media during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
