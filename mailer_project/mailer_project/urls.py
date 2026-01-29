"""
URL configuration for mailer_project project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='auth/login/', permanent=False)),
    path('admin/', admin.site.urls),
    path('auth/', include('auth_system.urls', namespace='auth_system')),
    path('dashboard/', include('email_queue.urls', namespace='email_queue')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
